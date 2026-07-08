from app import app, db
from flask import render_template, flash, redirect, url_for, request
from app.forms import LoginForm, RegistrationForm, EditProfileForm
from flask_login import current_user, login_user, logout_user, login_required
from app.models import (User, Project, UserProjectProgress, UserSmartStartStatus, SmartPlayChall, SmartPlayStage, SmartPlayPart, UserSmartPlayStats, UserProgressSmartChallenge, Material, Tool, SafetyGuideline)
from urllib.parse import urlparse

#Landing page for visitors and main page for logged-in users
@app.route('/')
@app.route('/index')
def index():
    if current_user.is_authenticated:
        #Dummy posts/projects added for early layout testing (mighten be able to change with overall project scope in mind for submission)
        user = {'username': current_user.username}
         # Dummy posts left over from early layout testing (no longer needed)
        # posts = [
        #     {'author': {'username': 'Jack'}, 'body': 'Beautiful day in Portland!'},
        #     {'author': {'username': 'Mary'}, 'body': 'The Avengers movie was so cool!'}
        # ]
        projects = [
            {'title': 'Building a garden fence', 'level': 'Intermediate', 'image': 'fence.png'},
            {'title': 'Planting a flower Bed', 'level': 'Beginner', 'image': 'flowers.png'},
            {'title': 'Sanding your wall', 'level': 'Beginner', 'image': 'sanding.png'},
            {'title': 'Upgrading Furniture', 'level': 'Advanced', 'image': 'painting.png'},
        ]
        return render_template("index.html", title='Home Page', projects=projects)
    return render_template("landing.html", title='Welcome')


#user registration for autehicating them, allowing access to the rest of the system
@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Congratulations, you are now a registered user!')
        return redirect(url_for('login'))
    return render_template('register.html', title='Register', form=form)

#Login 
@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user is None or not user.check_password(form.password.data):
            flash('Invalid username or password')
            return redirect(url_for('login'))
        login_user(user, remember=form.remember_me.data)
        next_page = request.args.get('next')
        if not next_page or urlparse(next_page).netloc != '':
            next_page = url_for('index')
        return redirect(next_page)
    return render_template('login.html', title='Sign In', form=form)

#Simply Logs out the user and redirects o the homepage
@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('index'))

#Loads user profile page showing status and progress
@app.route('/user/<username>')
@login_required
def user(username):
    user = User.query.filter_by(username=username).first_or_404()
    smart_status = user.smart_status
    completed_projects = UserProjectProgress.query.filter_by(user_id=user.id, is_completed=True).count()
    in_progress_projects = UserProjectProgress.query.filter(
        UserProjectProgress.user_id == user.id,
        UserProjectProgress.is_completed == False,
        UserProjectProgress.current_step > 0
    ).count()
    return render_template('user.html', user=user,completed_projects=completed_projects,in_progress_projects=in_progress_projects,smart_status=smart_status)


@app.route('/edit_profile', methods=['GET', 'POST'])
@login_required
def edit_profile():
    form = EditProfileForm()

    if form.validate_on_submit():
        current_user.username = form.username.data
        db.session.commit()
        flash('Your username has been updated!', 'success')
        return redirect(url_for('user', username=current_user.username))  #redirects to updated profile

    elif request.method == 'GET':
        form.username.data = current_user.username

    return render_template('edit_profile.html', title='Edit Profile', form=form)

@app.route('/shop')
@login_required
def shop():
    return render_template('shop.html', title='Shop')

@app.route('/info')
@login_required
def info():
    return render_template('info.html', title='Info')

#Lists all available projects or filters by category
@app.route('/projects')
def projects():
    category = request.args.get('category')
    projects = Project.query.filter_by(category=category).all() if category else Project.query.all()
    return render_template('projects.html', projects=projects)

#Displays the intro screen for a selected project
@app.route('/project/<int:project_id>/intro')
@login_required
def project_intro(project_id):
    project = Project.query.get_or_404(project_id)
    return render_template('project_intro.html', project=project)


#Main project step view — shows progress and whether it’s completed
@app.route('/project/<int:project_id>')
@login_required
def project_detail(project_id):
    project = Project.query.get_or_404(project_id)
    progress = UserProjectProgress.query.filter_by(user_id=current_user.id, project_id=project_id).first()
    current_progress = progress.current_step if progress else 0
    is_completed = progress.is_completed if progress else False
    return render_template('project_detail.html', project=project,
        current_progress=current_progress, is_completed=is_completed)


# Called when user updates their step progress (tick boxes)
@app.route('/project/<int:project_id>/progress', methods=['POST'])
@login_required
def update_progress(project_id):
    completed_steps = request.form.getlist('completed_steps')
    max_step = max(map(int, completed_steps)) if completed_steps else 1
    progress = UserProjectProgress.query.filter_by(user_id=current_user.id, project_id=project_id).first()
    if not progress:
        progress = UserProjectProgress(user_id=current_user.id, project_id=project_id, current_step=max_step)
        db.session.add(progress)
    else:
        progress.current_step = max_step
    db.session.commit()
    flash('Progress saved!')
    return redirect(url_for('project_detail', project_id=project_id))


#Called when user finishes the entire project — updates status and rewards
@app.route('/project/<int:project_id>/complete', methods=['POST'])
@login_required
def complete_project(project_id):
    project = Project.query.get_or_404(project_id)
    progress = UserProjectProgress.query.filter_by(user_id=current_user.id, project_id=project_id).first()
    if not progress:
        progress = UserProjectProgress(user_id=current_user.id, project_id=project_id)
        db.session.add(progress)
    progress.current_step = 999
    progress.is_completed = True

      #Update or create user status if needed
    status = current_user.smart_status
    if not status:
        status = UserSmartStartStatus(user_id=current_user.id, points=0, level='Beginner')
        db.session.add(status)
    if project.difficulty == 'Beginner':
        status.points += 2
        flash('Well done,You earned 2 points!')
    if status.hours_spent is None:
        status.hours_spent = 0.0
    if project.time_estimate:
        status.hours_spent += project.time_estimate
    if status.points >= 6 and status.level == 'Beginner':
        status.level = 'Intermediate'
        flash('Well done, Try some intermediate projects')
    db.session.commit()
    return redirect(url_for('project_detail', project_id=project_id, just_completed=True))

#The option for a user to restart a project from step 0 in line with their use requirements 
@app.route('/project/<int:project_id>/reset_steps', methods=['POST'])
@login_required
def reset_project_steps(project_id):
    progress = UserProjectProgress.query.filter_by(user_id=current_user.id, project_id=project_id).first()
    if progress:
        progress.current_step = 0
        progress.is_completed = False
        db.session.commit()
        flash("✅ Steps have been reset. You can now start again.")
    return redirect(url_for('project_detail', project_id=project_id))

#SmartPlay homepage — shows current challenge and star total
@app.route('/smartplay')
@login_required
def smartplay():
    challenge = SmartPlayChall.query.order_by(SmartPlayChall.id.desc()).first()
    stars = current_user.smartplay_stats.stars_earned if current_user.smartplay_stats else 0
    return render_template('smartplay/smartplay_index.html', challenge=challenge, stars=stars, saved=None)

#Intro view showing Beginner + Intermediate options
@app.route('/smartplay/<int:challenge_id>/intro')
@login_required
def smartplay_intro(challenge_id):
    challenge = SmartPlayChall.query.get_or_404(challenge_id)
    beginner_completed = UserProgressSmartChallenge.query.filter_by(
        user_id=current_user.id, challenge_id=challenge_id,
        stage_level='Beginner', completed=True
    ).first() is not None
    return render_template('smartplay/level_select.html', challenge=challenge, beginner_completed=beginner_completed)

#Shows instructions/materials/tools for the selected stage
@app.route('/smartplay/<int:challenge_id>/<string:level>/intro')
@login_required
def smartplay_level_intro(challenge_id, level):
    stage = SmartPlayStage.query.filter_by(challenge_id=challenge_id, level=level.capitalize()).first_or_404()
    materials = Material.query.filter_by(stage_id=stage.id).all()
    tools = Tool.query.filter_by(stage_id=stage.id).all()
    safety_guidelines = SafetyGuideline.query.filter_by(stage_id=stage.id).all()
    return render_template('smartplay/level_intro.html', stage=stage,
    materials=materials, tools=tools, safety_guidelines=safety_guidelines)


#Displays the actual SmartPlay stage steps
@app.route('/smartplay/<int:challenge_id>/<string:level>')
@login_required
def smartplay_stage_detail(challenge_id, level):
    stage = SmartPlayStage.query.filter_by(challenge_id=challenge_id, level=level.capitalize()).first_or_404()
    return render_template('smartplay/level_detail.html', stage=stage)


#User completes a SmartPlay stage — marks it done + awards stars
@app.route('/smartplay/<int:challenge_id>/<string:level>/submit', methods=['POST'])
@login_required
def complete_smartplay_stage(challenge_id, level):
    progress = UserProgressSmartChallenge.query.filter_by(
        user_id=current_user.id, challenge_id=challenge_id, stage_level=level.capitalize()
    ).first()

    # If the user hasn't completed this stage yet, record and reward it
    if not progress:
        progress = UserProgressSmartChallenge(
            user_id=current_user.id, challenge_id=challenge_id,
            stage_level=level.capitalize(), completed=True
        )
        db.session.add(progress)
        stats = current_user.smartplay_stats
        if not stats:
            stats = UserSmartPlayStats(user_id=current_user.id, stars_earned=0)
            db.session.add(stats)
        stats.stars_earned += 2 if level.lower() == 'beginner' else 4
        db.session.commit()
        flash(f"You earned {'2' if level.lower() == 'beginner' else '4'} ⭐!")
    return redirect(url_for('smartplay'))