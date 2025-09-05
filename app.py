from flask import Flask, request, jsonify
import pandas as pd
import random
import numpy as np

app = Flask(__name__, static_folder='.', static_url_path='')

class FitnessApp:
    def __init__(self):
        # Assumes the CSV files are in the same directory as app.py
        self.diets = pd.read_csv("diet_plans_full.csv")
        self.exercises = pd.read_csv("exercises_full.csv")

        self.diets.columns = self.diets.columns.str.strip().str.lower()
        self.exercises.columns = self.exercises.columns.str.strip().str.lower()

        self.diets.rename(columns={
            "meal": "meal_type",
            "base_quantity": "quantity_g",
            "base_calories": "calories",
            "protein": "protein_g",
            "carbs": "carbs_g",
            "fat": "fat_g"
        }, inplace=True)

        # FIX 1: Clean the quantity column by extracting numbers and converting to int
        self.diets['quantity_g'] = self.diets['quantity_g'].astype(str).str.extract('(\d+)').astype(int)

        self.exercise_intensity = {
            30: "High",
            60: "High",
            90: "Medium-High",
            120: "Medium",
            150: "Low",
            180: "Low"
        }

    def calculate_bmr(self, user_data):
        if user_data['gender'] == 'male':
            bmr = 10 * user_data['weight'] + 6.25 * user_data['height'] - 5 * user_data['age'] + 5
        else:
            bmr = 10 * user_data['weight'] + 6.25 * user_data['height'] - 5 * user_data['age'] - 161
        return bmr

    def select_exercises(self, user_data):
        intensity = self.exercise_intensity.get(user_data["challenge_days"], "Medium")

        filtered_exercises = self.exercises[self.exercises["intensity"].str.lower() == intensity.lower()]
        if filtered_exercises.empty:
            filtered_exercises = self.exercises

        upper_body = filtered_exercises[filtered_exercises['body_part'].isin(['Chest', 'Back', 'Arms', 'Shoulders'])]
        lower_body = filtered_exercises[filtered_exercises['body_part'] == 'Legs']
        core_cardio = filtered_exercises[filtered_exercises['body_part'].isin(['Core', 'Cardio', 'Full Body'])]

        chosen_exercises = []
        if not upper_body.empty:
            chosen_exercises.append(upper_body.sample(n=1))
        if not lower_body.empty:
            chosen_exercises.append(lower_body.sample(n=1))
        if not core_cardio.empty:
            chosen_exercises.append(core_cardio.sample(n=1))

        while len(chosen_exercises) < 3 and not filtered_exercises.empty:
            chosen_exercises.append(filtered_exercises.sample(n=1))

        final_choices = pd.concat(chosen_exercises)
        total_calories = final_choices["calories_burned"].sum()

        return {
            "intensity": str(intensity),
            "exercises": final_choices[["exercise", "body_part", "duration_min", "calories_burned"]].to_dict(orient="records"),
            "total_calories": int(total_calories)  # ✅ cast to Python int
        }

    def generate_diet_plan(self, user_data, target_calories):
        filtered = self.diets[
            (self.diets["location"].str.lower() == user_data["location"]) &
            (self.diets["diet_type"].str.lower() == user_data["diet_pref"])
        ]

        if filtered.empty:
            filtered = self.diets[
                (self.diets["location"].str.lower() == "india") &
                (self.diets["diet_type"].str.lower() == "veg")
            ]

        plan = {}
        calories_per_meal = target_calories / 3

        for meal_name in ["breakfast", "lunch", "dinner"]:
            meal_options = filtered[filtered["meal_type"].str.lower() == meal_name].copy()

            if not meal_options.empty:
                meal_options['calorie_diff'] = abs(meal_options['calories'] - calories_per_meal)
                chosen = meal_options.sort_values('calorie_diff').iloc[0]

                plan[meal_name] = {
                    "food": str(chosen["food_item"]),
                    "quantity_g": int(chosen["quantity_g"]),
                    "calories": int(chosen["calories"]),
                    "protein": float(chosen["protein_g"]),
                    "carbs": float(chosen["carbs_g"]),
                    "fat": float(chosen["fat_g"])
                }
        return plan

fitness_app_instance = FitnessApp()

@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/generate_plan', methods=['POST'])
def generate_plan():
    user_data = request.json

    bmr = fitness_app_instance.calculate_bmr(user_data)
    workout_plan = fitness_app_instance.select_exercises(user_data)

    diet_target_calories = bmr - workout_plan['total_calories']
    diet_plan = fitness_app_instance.generate_diet_plan(user_data, diet_target_calories)

    if not diet_plan:
        return jsonify({"error": "Could not generate a diet plan with the provided options."}), 400

    response_data = {
        "user_profile": {
            "age": int(user_data['age']),
            "gender": str(user_data['gender']),
            "weight": float(user_data['weight']),
            "height": float(user_data['height']),
            "diet_pref": str(user_data['diet_pref']),
            "challenge_days": int(user_data['challenge_days']),
            "location": str(user_data['location']),
            "bmr": int(round(bmr, 0)),
            "target_daily_intake": int(round(diet_target_calories, 0))
        },
        "workout_plan": workout_plan,
        "diet_plan": diet_plan
    }

    return jsonify(response_data)

if __name__ == '__main__':
    app.run(debug=True)
