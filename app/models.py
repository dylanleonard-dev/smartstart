# Importing necessary modules for password hashing, login handling, and database interaction
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from datetime import datetime
from app import db, login
from sqlalchemy.dialects.sqlite import JSON  #Used this when needing to store mutliple images in a single field for my SmartPlay Projects similar to my figma design 

#Used this fuction to simply retrieve a user by ID from the back end database
@login.user_loader
def load_user(id):
    return User.query.get(int(id))


#User Model 

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True)
    email = db.Column(db.String(120), index=True, unique=True)
    password_hash = db.Column(db.String(128))
    posts = db.relationship('Post', backref='author', lazy='dynamic')
    
    #For my relationship with user and projectprogress, a 1 to many relationship with the amount of projects and users can be at mutkiple stages on these projects 
    progress = db.relationship('UserProjectProgress', backref='user', lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    #After my password hashed for registering and checking password, this string us useful for debugging 
    def __repr__(self):
        return f'<User {self.username}>'



#Post Model 

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    body = db.Column(db.Text)
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    def __repr__(self):
        return f'<Post {self.body}>'



# PROJECTS - Main part of my code stores project data, ficculties and estimated time of projects 
class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    difficulty = db.Column(db.String(20), default='Beginner')
    title = db.Column(db.String(150))
    description = db.Column(db.Text)
    category = db.Column(db.String(50))  #Gardening, Home Aesthetics, etc.
    image = db.Column(db.String(150))  #Cover image
    time_estimate = db.Column(db.Float)          #(db.String(50))
    
    #Here are the tools, safety, material, steps relationships linking to projects 
    materials = db.relationship('Material', backref='project', lazy=True)
    tools = db.relationship('Tool', backref='project', lazy=True)
    safety_guidelines = db.relationship('SafetyGuideline', backref='project', lazy=True)
    steps = db.relationship('Step', backref='project', lazy=True)
    progress = db.relationship('UserProjectProgress', backref='project', lazy=True)

    def __repr__(self):
        return f'<Project {self.title}>'



#MATERIALS - assigned to either a project or SmartPlay used in both 

class Material(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    quantity = db.Column(db.String(50))

     #can belong to either a Project or a SmartPlayStage
    project_id = db.Column(db.Integer, db.ForeignKey('project.id'), nullable=True)
    stage_id = db.Column(db.Integer, db.ForeignKey('smart_play_stage.id'), nullable=True)


    def __repr__(self):
        return f'<Material {self.name}>'

#Tools - Similar to Materials 

class Tool(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    
    #Link here to be reused in either Projects or SmartPlay
    project_id = db.Column(db.Integer, db.ForeignKey('project.id'), nullable=True)
    stage_id = db.Column(db.Integer, db.ForeignKey('smart_play_stage.id'), nullable=True)

    def __repr__(self):
        return f'<Tool {self.name}>'


# Safety - Similar to Materials 

class SafetyGuideline(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.Text)
    
    #Link here to be reused in either Projects or SmartPlay
    project_id = db.Column(db.Integer, db.ForeignKey('project.id'), nullable=True)
    stage_id = db.Column(db.Integer, db.ForeignKey('smart_play_stage.id'), nullable=True)

    def __repr__(self):
        return f'<SafetyGuideline {self.description[:20]}...>'



#Project steps for structure 

class Step(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    step_number = db.Column(db.Integer) #Step order
    description = db.Column(db.Text)
    image = db.Column(db.String(150))  #Images for steps 

    #Then the link to speciifc project when using a test.py
    project_id = db.Column(db.Integer, db.ForeignKey('project.id'))

    def __repr__(self):
        return f'<Step {self.step_number} of Project {self.project_id}>'



#Users progress on a specifc project here 

class UserProjectProgress(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    project_id = db.Column(db.Integer, db.ForeignKey('project.id'))
    
    #Here we cn track where the user left of if the clicks a step or completed it 
    current_step = db.Column(db.Integer, default=1)
    is_completed = db.Column(db.Boolean, default=False)
    time_spent = db.Column(db.Float, default=0.0)  # In hours

    def __repr__(self):
        return f'<Progress User {self.user_id} Project {self.project_id}>'
    

#Tracks the user's overall SmartStart status — used to display their level, points earned, and total time spent on DIY

class UserSmartStartStatus(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), unique=True)
    level = db.Column(db.String(20), default='Beginner')  #Can be Beginner, Intermediate, Advanced
    points = db.Column(db.Integer, default=0)
    hours_spent = db.Column(db.Float, default=0.0)  #Tracked as float for partial hour accuracy

#One-to-one relationship with the User model
    user = db.relationship('User', backref=db.backref('smart_status', uselist=False))


#Stores each weekly SmartPlay challenge — includes expiry date and cover info
class SmartPlayChall(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150))
    description = db.Column(db.Text)
    image = db.Column(db.String(150)) #Images for the cover of each challenge 
    available_until = db.Column(db.Date) #Didnt get to implement an automated expiry data was intended for expiration data for challenges (future) 
    stages = db.relationship('SmartPlayStage', backref='challenge', lazy=True)  #One challenge has mutliple stages 

    def __repr__(self):
        return f'<SmartPlayChall {self.title}>'

#Represents each stage (Beginner or Intermediate) in a SmartPlay challenge
class SmartPlayStage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    challenge_id = db.Column(db.Integer, db.ForeignKey('smart_play_chall.id'), nullable=False)
    level = db.Column(db.String(20))  #Beginner or Intermediate
    title = db.Column(db.String(100))
    description = db.Column(db.Text)
    image = db.Column(db.String(150)) #Image of stage 

    #Relationships as seen before connecting sub parts such as place, tools etc
    parts = db.relationship('SmartPlayPart', backref='stage', lazy=True)
    materials = db.relationship('Material', backref='smart_stage', lazy=True)
    tools = db.relationship('Tool', backref='smart_stage', lazy=True)
    safety_guidelines = db.relationship('SafetyGuideline', backref='smart_stage', lazy=True)


    def __repr__(self):
        return f'<Stage {self.level} of Challenge {self.challenge_id}>'

#Each stage is broken down into multiple parts (like steps) — similar to project steps
class SmartPlayPart(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    stage_id = db.Column(db.Integer, db.ForeignKey('smart_play_stage.id'), nullable=False)
    step_number = db.Column(db.Integer)
    description = db.Column(db.Text)
    images = db.Column(JSON)  # used to sucessfully Store list of image filenames

    def __repr__(self):
        return f'<SmartPlayPart Step {self.step_number} of Stage {self.stage_id}>'
    

#Tracks how many stars the user has earned from completing SmartPlay challenges    
class UserSmartPlayStats(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), unique=True)
    stars_earned = db.Column(db.Integer, default=0) #Used for unlocking features (future rewardes)

    user = db.relationship('User', backref=db.backref('smartplay_stats', uselist=False))

    def __repr__(self):
        return f'<SmartPlayStats for User {self.user_id}: {self.stars_earned} ⭐>'

#Tracks which challenges/stages the user has completed — needed to unlock intermediate levels or more advnanced future levels 
class UserProgressSmartChallenge(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    challenge_id = db.Column(db.Integer, db.ForeignKey('smart_play_chall.id'))
    stage_level = db.Column(db.String(20))  #Beginner or Intermediate - stored as text
    completed = db.Column(db.Boolean, default=False) #Tracks completion state of the specific challenge stage

    def __repr__(self):
        return f'<UserProgressSmartChallenge user={self.user_id} challenge={self.challenge_id} level={self.stage_level}>'
