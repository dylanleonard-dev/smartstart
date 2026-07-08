from datetime import datetime
from app import app, db
from app.models import (Project, Material, Tool, SafetyGuideline, Step,SmartPlayChall, SmartPlayStage, SmartPlayPart)

with app.app_context():
    # Clears all data for reset 
    SmartPlayPart.query.delete()
    SmartPlayStage.query.delete()
    SmartPlayChall.query.delete()
    Step.query.delete()
    SafetyGuideline.query.delete()
    Tool.query.delete()
    Material.query.delete()
    Project.query.delete()
    db.session.commit()

# PROJECT 1: Garden Bed
    project1 = Project(
        title="Building a Pallet Collar Garden Bed",
        description="Learn how to build a raised garden bed using pallet collars.",
        category="Gardening",
        time_estimate=0.5,
        image="garden_bed.jpg"
    )
    db.session.add(project1)
    db.session.commit()

    db.session.add_all([
        Material(name="4 untreated wooden pieces", quantity="4", project_id=project1.id),
        Material(name="Drill with 5cm bit", quantity="1", project_id=project1.id),
        Material(name="Screws", quantity="16", project_id=project1.id),
        Tool(name="Drill", project_id=project1.id),
        Tool(name="Measuring Tape", project_id=project1.id),
        Tool(name="Saw", project_id=project1.id),
        SafetyGuideline(description="Wear safety glasses to protect your eyes.", project_id=project1.id),
        SafetyGuideline(description="Wear gloves to improve grip and protect hands.", project_id=project1.id),
        SafetyGuideline(description="Work in a safe, well-ventilated area.", project_id=project1.id)
    ])

    steps1 = [
        Step(step_number=1, description="Clear the garden space where you'll place the wooden bed.", image="step1.jpg", project_id=project1.id),
        Step(step_number=2, description="Cut your wood to size and drill pilot holes.", image="step2.jpg", project_id=project1.id),
        Step(step_number=3, description="Assemble the frame using screws and a drill.", image="step3.jpg", project_id=project1.id),
        Step(step_number=4, description="Secure all sides and check for stability.", image="step4.jpg", project_id=project1.id),
        Step(step_number=5, description="Place your garden bed in its final location and fill with soil.", image="step5.jpg", project_id=project1.id),
    ]
    db.session.add_all(steps1)

    #PROJECT 2: Paint Wall
    project2 = Project(
        title="Painting a inside Wall",
        description="Smooth and repaint an interior wall for a clean finish.",
        category="Home Aesthetics",
        time_estimate=1.0,
        image="PaintingWall1.jpg"
    )
    db.session.add(project2)
    db.session.commit()

    db.session.add_all([
        Material(name="Paint Samples", quantity="1+", project_id=project2.id),
        Material(name="Masking paper", quantity="1 role", project_id=project2.id),
        Material(name="Paint stir sticks", quantity="1+", project_id=project2.id),
        Material(name="Primer", quantity="1 tin", project_id=project2.id),
        Material(name="Trim Paint", quantity="1 tin", project_id=project2.id),
        Material(name="Optional: Heavy Duty Wall Cleaner", quantity="1 Bottle", project_id=project2.id),
        Material(name="Chosen Nap Roller Sleeve", quantity="2", project_id=project2.id),
        Material(name="Putty compound", quantity="1 tin", project_id=project2.id),
        Tool(name="Paint roller", project_id=project2.id),
        Tool(name="Bucket", project_id=project2.id),
        Tool(name="Drop Cloth", project_id=project2.id),
        Tool(name="Putty Knife", project_id=project2.id),
        Tool(name="Paint Brush set", project_id=project2.id),
        Tool(name="Paint Tray", project_id=project2.id),
        Tool(name="Sponge", project_id=project2.id),
        Tool(name="Optional: Stepladder", project_id=project2.id),
        SafetyGuideline(description="Wear a dust mask to protect your lungs.", project_id=project2.id),
        SafetyGuideline(description="Ensure room is well-ventilated when using paint.", project_id=project2.id)
    ])

    steps2 = [
        Step(step_number=1, description="Try sample paint on wall and let dry to confirm choice.", image="PaintingWall1.jpg", project_id=project2.id),
        Step(step_number=2, description="Protect furniture, tape floors, and lay drop cloths.", image="PaintingWall2.jpg", project_id=project2.id),
        Step(step_number=3, description="Wipe wall with rag and sponge to remove dust.", image="PaintingWall3.jpg", project_id=project2.id),
        Step(step_number=4, description="Fill holes and cracks with putty knife.", image="PaintingWall4.jpg", project_id=project2.id),
        Step(step_number=5, description="Tape trim and edges for clean lines.", image="PaintingWall5.jpg", project_id=project2.id),
        Step(step_number=6, description="‘Cut in’ with paint brush for edges.", image="PaintingWall6.jpg", project_id=project2.id),
        Step(step_number=7, description="Roll on paint using nap roller, overlapping layers.", image="PaintingWall7.jpg", project_id=project2.id),
        Step(step_number=8, description="Peel tape off carefully and clean equipment.", image="PaintingWall8.jpg", project_id=project2.id),
    ]
    db.session.add_all(steps2)

   
#PROJECT 3: Garden Path
   
    garden_path = Project(
        title="Building a Garden Path",
        description="Design and lay a beautiful garden path using paving stones and wood features.",
        category="Gardening",
        difficulty="Intermediate",
        time_estimate=1.0,
        image="pathway.jpg"
    )
    db.session.add(garden_path)
    db.session.commit()

    db.session.add_all([
        Material(name="Paving stones", quantity="20", project_id=garden_path.id),
        Material(name="Wooden edging", quantity="6 meters", project_id=garden_path.id),
        Material(name="Sand", quantity="2 bags", project_id=garden_path.id),
        Tool(name="Shovel", project_id=garden_path.id),
        Tool(name="Rubber mallet", project_id=garden_path.id),
        Tool(name="Spirit level", project_id=garden_path.id),
        SafetyGuideline(description="Wear gloves and sturdy boots.", project_id=garden_path.id),
        SafetyGuideline(description="Use proper lifting techniques.", project_id=garden_path.id)
    ])

    steps_path = [
        Step(step_number=1, description="Mark path and remove grass/soil.", image="path_step1.jpg", project_id=garden_path.id),
        Step(step_number=2, description="Level ground and add sand.", image="path_step2.jpg", project_id=garden_path.id),
        Step(step_number=3, description="Place paving stones firmly.", image="path_step3.jpg", project_id=garden_path.id),
        Step(step_number=4, description="Add wooden edging to sides.", image="path_step4.jpg", project_id=garden_path.id),
        Step(step_number=5, description="Brush sand over to lock stones.", image="path_step5.jpg", project_id=garden_path.id),
    ]
    db.session.add_all(steps_path)

    baby_clock = Project(
        title="Newborn Baby Clock",
        description="Create a DIY clock using your baby’s birth time and footprints.",
        category="Family",
        difficulty="Beginner",
        time_estimate=1.0,
        image="Newborn Footprint Clock.jpg"
    )
    db.session.add(baby_clock)
    db.session.commit()

    steps_baby_clock = [
        Step(step_number=1, description="Gather materials and clean surface.", image="clock1.jpg", project_id=baby_clock.id),
        Step(step_number=2, description="Print or write baby’s birth time.", image="clock2.jpg", project_id=baby_clock.id),
        Step(step_number=3, description="Apply paint to baby's foot gently.", image="clock3.jpg", project_id=baby_clock.id),
        Step(step_number=4, description="Press foot onto clock backing.", image="clock4.jpg", project_id=baby_clock.id),
        Step(step_number=5, description="Attach clock hands and mechanism.", image="clock5.jpg", project_id=baby_clock.id),
        Step(step_number=6, description="Let dry and hang up your clock!", image="clock6.jpg", project_id=baby_clock.id)
    ]
    db.session.add_all(steps_baby_clock)

# PROJECT 5: Baby Foot/Hand Print Frame
    baby_frame = Project(
        title="Baby Foot/Hand Print Frame",
        description="Make a keepsake frame with your baby's hand or foot print.",
        category="Family",
        difficulty="Beginner",
        time_estimate=0.75,
        image="baby_frame.jpg"
    )
    db.session.add(baby_frame)
    db.session.commit()

    steps_baby_frame = [
        Step(step_number=1, description="Remove glass from frame and prep space.", image="frame1.jpg", project_id=baby_frame.id),
        Step(step_number=2, description="Gently paint baby's hand or foot.", image="frame2.jpg", project_id=baby_frame.id),
        Step(step_number=3, description="Press firmly on paper or canvas.", image="frame3.jpg", project_id=baby_frame.id),
        Step(step_number=4, description="Add name and date below print.", image="frame4.jpg", project_id=baby_frame.id),
        Step(step_number=5, description="Let it dry completely.", image="frame5.jpg", project_id=baby_frame.id),
        Step(step_number=6, description="Place artwork back into frame.", image="frame6.jpg", project_id=baby_frame.id)
    ]
    db.session.add_all(steps_baby_frame)

#SMARTPLAY: Birdhouse Challenge
    challenge = SmartPlayChall(
        title="Building A Bird House",
        description="Build a birdhouse with two levels of difficulty.",
        image="birdhouse_cover.jpg"
    )
    db.session.add(challenge)
    db.session.commit()

    # Beginner Stage
    beginner_stage = SmartPlayStage(
        challenge_id=challenge.id,
        level="Beginner",
        title="Beginner lvl 1",
        description="Simple birdhouse construction",
        image="Bh1.png"
    )
    db.session.add(beginner_stage)
    db.session.commit()

    db.session.add_all([
        Material(name="58 Arts & Crafts Wooden Popsicles", quantity="58", stage_id=beginner_stage.id),
        Material(name="Glue", quantity="1 Bottle", stage_id=beginner_stage.id),
        Tool(name="No Tools required", stage_id=beginner_stage.id),
        SafetyGuideline(description="Ensure glue is non-toxic.", stage_id=beginner_stage.id),
        SafetyGuideline(description="Use untreated popsicle sticks.", stage_id=beginner_stage.id),
        SafetyGuideline(description="Ventilate the room well.", stage_id=beginner_stage.id),
        SafetyGuideline(description="Handle hot glue carefully.", stage_id=beginner_stage.id)
    ])

    beginner_parts = [
        SmartPlayPart(stage_id=beginner_stage.id, step_number=1, description="Glue 9 popsicles and support sticks.", images=["Bird Step 1 - Copy.png", "Bird Step 1b - Copy.png", "Bird Step 3 - Copy.png"]),
        SmartPlayPart(stage_id=beginner_stage.id, step_number=2, description="Build walls and support with tape.", images=["Bird Step 6 - Copy.png", "Bird Step 7 - Copy.png"]),
        SmartPlayPart(stage_id=beginner_stage.id, step_number=3, description="Glue support frame pieces.", images=["Bird Step 8 - Copy.png", "Bird Step 9 - Copy.png"]),
        SmartPlayPart(stage_id=beginner_stage.id, step_number=4, description="Attach support frames to walls.", images=["Bird Step 10 - Copy.png", "Bird Step 11 - Copy.png", "Bird Step 12 - Copy.png"]),
        SmartPlayPart(stage_id=beginner_stage.id, step_number=5, description="Attach roof frame corners.", images=["Bird Step 12 - Copy.png"]),
        SmartPlayPart(stage_id=beginner_stage.id, step_number=6, description="Build 2 roof panels from popsicles.", images=["Bird Step 14 - Copy.png", "Bird Step 15 - Copy.png", "Bird Step 16 - Copy.png"]),
        SmartPlayPart(stage_id=beginner_stage.id, step_number=7, description="Glue roof panels on top of house.", images=["Bird Step 17 - Copy.png", "Bird Step 19 - Copy.png", "Bird Step 20 - Copy.png"]),
    ]
    db.session.add_all(beginner_parts)

    # Intermediate Stage
    intermediate_stage = SmartPlayStage(
        challenge_id=challenge.id,
        level="Intermediate",
        title="Advanced lvl 2",
        description="Paint, perch, and finish the birdhouse.",
        image="Wooden Birdhouse - Copy.png"
    )
    db.session.add(intermediate_stage)
    db.session.commit()

    db.session.add_all([
        Material(name="Paint", quantity="1 pot", stage_id=intermediate_stage.id),
        Material(name="Wooden perch", quantity="1", stage_id=intermediate_stage.id),
        Tool(name="Paintbrush", stage_id=intermediate_stage.id),
        Tool(name="Drill", stage_id=intermediate_stage.id),
        SafetyGuideline(description="Work in a ventilated space.", stage_id=intermediate_stage.id),
        SafetyGuideline(description="Wear safety goggles while drilling.", stage_id=intermediate_stage.id)
    ])

    intermediate_parts = [
        SmartPlayPart(stage_id=intermediate_stage.id, step_number=1, description="Paint your birdhouse.", images=["intermediate_step1.jpg"]),
        SmartPlayPart(stage_id=intermediate_stage.id, step_number=2, description="Add perch and ventilation holes.", images=["intermediate_step2.jpg"]),
        SmartPlayPart(stage_id=intermediate_stage.id, step_number=3, description="Mount securely on wall or tree.", images=["intermediate_step3a.jpg", "intermediate_step3b.jpg"])
    ]
    db.session.add_all(intermediate_parts)

    db.session.commit()
    print("✅ All projects and SmartPlay challenge seeded!")
