# Populates the database with dummy data for development and testing. Does NOT reset the schema.

from datetime import date, timedelta
from main import create_app
from models import db
from models.user import User
from models.user_profile import UserProfile
from models.workout import Workout
from models.nutrition_plan import NutritionPlan
from models.message import Message


def seed():
    app = create_app()
    with app.app_context():
        print("[INFO] Clearing non-admin user data...")

        # Remove all non-admin users (cascades to profiles)
        User.query.filter(User.role != "admin").delete()

        # Remove all content
        Workout.query.delete()
        NutritionPlan.query.delete()
        Message.query.delete()

        db.session.commit()

        # Dummy Users
        users_data = [
            {"username": "alice_fit", "email": "alice@example.com", "password": "password123"},
            {"username": "bob_wellness", "email": "bob@example.com", "password": "password123"},
            {"username": "carol_yoga", "email": "carol@example.com", "password": "password123"},
            {"username": "david_gains", "email": "david@example.com", "password": "password123"},
            {"username": "eve_runner", "email": "eve@example.com", "password": "password123"},
        ]

        profiles_data = [
            {
                "full_name": "Alice Johnson", "age": 28, "gender": "female",
                "date_of_birth": date(1996, 4, 15), "phone_number": "+1-555-0101",
                "height_cm": 165.0, "weight_kg": 62.0,
                "waist_cm": 72.0, "hip_cm": 94.0, "chest_cm": 88.0,
                "body_fat_percentage": 22.0, "muscle_mass_percentage": 35.0,
                "fitness_goal": "weight_loss", "activity_level": "moderately_active",
                "preferred_workout_type": "cardio",
                "dietary_preference": "vegetarian",
                "sleep_hours_per_day": 7.5, "water_intake_litres_per_day": 2.5,
                "stress_level": "low",
            },
            {
                "full_name": "Bob Smith", "age": 35, "gender": "male",
                "date_of_birth": date(1989, 8, 22), "phone_number": "+1-555-0202",
                "height_cm": 178.0, "weight_kg": 85.0,
                "waist_cm": 88.0, "hip_cm": 98.0, "chest_cm": 102.0,
                "body_fat_percentage": 18.0, "muscle_mass_percentage": 42.0,
                "fitness_goal": "muscle_gain", "activity_level": "very_active",
                "preferred_workout_type": "strength_training",
                "dietary_preference": "non_vegetarian",
                "sleep_hours_per_day": 7.0, "water_intake_litres_per_day": 3.0,
                "stress_level": "medium",
            },
            {
                "full_name": "Carol Williams", "age": 31, "gender": "female",
                "date_of_birth": date(1993, 1, 10), "phone_number": "+1-555-0303",
                "height_cm": 162.0, "weight_kg": 58.0,
                "fitness_goal": "flexibility", "activity_level": "lightly_active",
                "preferred_workout_type": "yoga",
                "dietary_preference": "vegan",
                "sleep_hours_per_day": 8.0, "water_intake_litres_per_day": 2.0,
                "stress_level": "low",
            },
            {
                "full_name": "David Brown", "age": 42, "gender": "male",
                "date_of_birth": date(1982, 6, 5), "phone_number": "+1-555-0404",
                "height_cm": 182.0, "weight_kg": 90.0,
                "fitness_goal": "muscle_gain", "activity_level": "very_active",
                "preferred_workout_type": "strength_training",
                "dietary_preference": "keto",
                "sleep_hours_per_day": 6.5, "water_intake_litres_per_day": 3.5,
                "stress_level": "high",
                "medical_conditions": "Mild hypertension",
                "current_medications": "Lisinopril 5mg",
            },
            {
                "full_name": "Eve Davis", "age": 26, "gender": "female",
                "date_of_birth": date(1998, 11, 30), "phone_number": "+1-555-0505",
                "height_cm": 170.0, "weight_kg": 65.0,
                "fitness_goal": "endurance", "activity_level": "very_active",
                "preferred_workout_type": "cardio",
                "dietary_preference": "balanced",
                "sleep_hours_per_day": 8.5, "water_intake_litres_per_day": 2.8,
                "stress_level": "low",
            },
        ]

        created_users = []
        for i, ud in enumerate(users_data):
            u = User(username=ud["username"], email=ud["email"], role="user")
            u.set_password(ud["password"])
            db.session.add(u)
            db.session.flush()
            created_users.append(u)

            pd = profiles_data[i]
            p = UserProfile(user_id=u.id, **pd)
            p.update_bmi()
            db.session.add(p)

        db.session.flush()

        # Dummy Workouts 
        workouts = [
            Workout(
                title="Full Body HIIT - 30 Minutes",
                caption="A high-intensity interval training session targeting all major muscle groups. Great for burning calories and building endurance. YoutTube link: https://www.youtube.com/watch?v=Xw5b9prgVkU",
                file_url="sample_media/sample_workout.mp4", file_type="mp4",
            ),
            Workout(
                title="Upper Body Strength Training",
                caption="Focus on chest, shoulders, and back with this 45-minute strength session. Suitable for intermediate level. YoutTube link: https://www.youtube.com/watch?v=Xw5b9prgVkU",
                file_url="sample_media/sample_workout.mp4", file_type="mp4",
            ),
            Workout(
                title="Morning Yoga Flow - Energise Your Day",
                caption="A 20-minute gentle yoga flow to wake up your body, improve flexibility, and set a positive tone for the day. YoutTube link: https://www.youtube.com/watch?v=Xw5b9prgVkU",
                file_url="sample_media/sample_workout.mp4", file_type="mp4",
            ),
            Workout(
                title="5K Running Plan - Week 1",
                caption="Beginner-friendly guided audio run. Includes warm-up, intervals, and cool-down. Perfect for new runners. YoutTube link: https://www.youtube.com/watch?v=Xw5b9prgVkU",
                file_url="sample_media/sample_workout.mp4", file_type="mp4",
            ),
            Workout(
                title="Core & Abs Blast - 15 Minutes",
                caption="No equipment needed. Targets transverse abdominis, obliques, and lower back for a strong, stable core. YoutTube link: https://www.youtube.com/watch?v=Xw5b9prgVkU",
                file_url="sample_media/sample_workout.mp4", file_type="mp4",
            ),
        ]
        for w in workouts:
            db.session.add(w)

        # Dummy Nutrition Plans
        nutrition_plans = [
            NutritionPlan(
                title="7-Day Weight Loss Meal Plan",
                caption="A calorie-controlled meal plan with balanced macros designed to promote healthy, sustainable weight loss. Source: South Indian Diet Plan by AstraZeneca",
                file_url="sample_media/sample_dietplan.pdf", file_type="pdf",
            ),
            NutritionPlan(
                title="High-Protein Muscle Building Plan",
                caption="Optimised for lean muscle gain. Includes pre and post-workout nutrition timing guidelines. Source: South Indian Diet Plan by AstraZeneca",
                file_url="sample_media/sample_dietplan.pdf", file_type="pdf",
            ),
            NutritionPlan(
                title="Plant-Based Vegan Nutrition Guide",
                caption="Complete plant-based eating plan ensuring adequate protein, B12, iron, and omega-3 intake. Source: South Indian Diet Plan by AstraZeneca",
                file_url="sample_media/sample_dietplan.pdf", file_type="pdf",
            ),
            NutritionPlan(
                title="Keto Starter Plan - Week 1",
                caption="Beginner-friendly ketogenic diet plan with sample meals, shopping list, and macro targets. Source: South Indian Diet Plan by AstraZeneca",
                file_url="sample_media/sample_dietplan.pdf", file_type="pdf",
            ),
            NutritionPlan(
                title="Anti-Inflammatory Mediterranean Diet",
                caption="Heart-healthy eating plan based on the Mediterranean diet. Reduces inflammation and supports longevity. Source: South Indian Diet Plan by AstraZeneca",
                file_url="sample_media/sample_dietplan.pdf", file_type="pdf",
            ),
        ]
        for n in nutrition_plans:
            db.session.add(n)

        # Dummy Messages
        messages = [
            Message(
                title="Hydration Reminder 💧",
                content="Did you know that even mild dehydration can reduce your workout performance by up to <b>20%</b>? Aim for at least <b>2-3 litres of water</b> every day. Keep a bottle handy and sip throughout the day!",
                image_url=None,
            ),
            Message(
                title="Sleep: Your Secret Weapon 😴",
                content="Quality sleep is where recovery happens. During deep sleep, your body repairs muscle tissue, consolidates memory, and balances hormones. Aim for <b>7-9 hours</b> per night for optimal results. <i>Rest is part of the training!</i>",
                image_url=None,
            ),
            Message(
                title="New Workout Videos Available! 🏋️",
                content="We've just added <b>5 brand new workout sessions</b> to the platform, including HIIT, yoga, and strength training. Head to the <b>Workouts</b> tab to check them out. Remember: consistency beats intensity every time.",
                image_url=None,
            ),
            Message(
                title="Mindfulness Tip of the Week 🧘",
                content="<b>Stress management is fitness too.</b> Try this: take 5 minutes each morning to sit quietly, breathe deeply, and set an intention for the day. Even small mindfulness habits can dramatically reduce cortisol levels and improve your overall wellbeing. 🌿",
                image_url=None,
            ),
            Message(
                title="Welcome to GlowwMode! 🎉",
                content="<b>Welcome aboard!</b> We're thrilled to have you as part of the GlowwMode community. Your journey to a healthier, happier you starts today. Explore our workouts, nutrition plans, and let's crush those goals together! 💪",
                image_url="sample_media/sample_message_image.png",
            ),
        ]
        for m in messages:
            db.session.add(m)

        db.session.commit()
        print(f"[INFO] Seeded {len(created_users)} users, {len(workouts)} workouts, "
              f"{len(nutrition_plans)} nutrition plans, {len(messages)} messages.")
        print("[INFO] Seed complete.")


if __name__ == "__main__":
    seed()
