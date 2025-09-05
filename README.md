# FitYatra - Fitness Challenge Planner

FitYatra is a full-stack web application designed to generate personalized daily workout and diet plans. It takes user details like age, weight, height, and dietary preferences to create a customized fitness and nutrition plan based on a data-driven approach.

## 🌟 Features

* **Personalized Plan Generation**: Creates unique fitness and diet plans based on user's physical attributes and preferences.
* **BMR Calculation**: Automatically calculates the user's Basal Metabolic Rate (BMR) using the Mifflin-St Jeor Equation to determine baseline calorie needs.
* **Custom Workout Plan**:
    * Selects exercises based on an intensity level derived from the user's chosen challenge duration.
    * Provides a balanced workout targeting different body parts like upper body, lower body, and core.
* **Tailored Diet Plan**:
    * Generates a 3-meal daily diet plan (Breakfast, Lunch, Dinner).
    * Matches meals based on the user's cuisine preference (e.g., India, Italy, Japan) and diet type (Veg/Non-Veg).
    * Optimizes meal selection to align with the user's target daily calorie intake.
* **Interactive Web Interface**: A clean and responsive user interface for easy data input and clear presentation of the generated plan.

## 💻 Technology Stack

* **Backend**: Python
    * **Framework**: Flask
    * **Data Manipulation**: Pandas, NumPy
* **Frontend**:
    * **Structure**: HTML
    * **Styling**: CSS
    * **Interactivity**: JavaScript
* **Data Source**: CSV

## 📁 File Structure
├── app.py              # Main Flask backend server and core logic

├── diet_plans_full.csv # Dataset containing diet and nutrition information

├── exercises_full.csv  # Dataset containing exercise information

├── index.html          # Frontend HTML page for user input

├── script.js           # JavaScript for form submission and API calls

└── style.css           # CSS for styling the user interface


## 🚀 Setup and Installation

Follow these steps to run the project locally:

1.  **Clone the Repository**
    ```sh
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create and Activate a Virtual Environment** (Recommended)
    ```sh
    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate

    # For Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install Dependencies**
    The application requires Flask, Pandas, and NumPy.
    ```sh
    pip install Flask pandas numpy
    ```

4.  **Run the Application**
    Execute the `app.py` script to start the Flask server.
    ```sh
    python app.py
    ```

5.  **Access the Application**
    Open your web browser and navigate to:
    `http://127.0.0.1:5000`

## ⚙️ How It Works

1.  The user visits the webpage and fills in their personal and fitness details into the form.
2.  Upon clicking "Generate My Plan", a JavaScript function triggers a `POST` request to the backend `/generate_plan` endpoint with the user's data in JSON format.
3.  The Flask server receives the request and processes the data. It calculates the user's BMR, selects a suitable workout routine, and then curates a diet plan that matches the target calorie intake.
4.  The server sends the complete, structured plan back to the frontend as a JSON response.
5.  The JavaScript on the client-side receives this response and dynamically renders the plan on the webpage for the user to view.

## 🌐 API Endpoint

The application uses a single API endpoint to generate plans.

* **URL**: `/generate_plan`
* **Method**: `POST`
* **Request Body**:
    A JSON object containing the user's profile.
    ```json
    {
        "age": 30,
        "gender": "female",
        "weight": 60,
        "height": 165,
        "diet_pref": "veg",
        "challenge_days": 90,
        "location": "italy"
    }
    ```
* **Success Response**:
    A JSON object containing the user's profile summary, workout plan, and diet plan.

```json
{
    "user_profile": {
        "age": 30,
        "gender": "female",
        "weight": 60,
        "height": 165,
        "diet_pref": "veg",
        "challenge_days": 90,
        "location": "italy",
        "bmr": 1308,
        "target_daily_intake": 1108
    },
    "workout_plan": {
        "intensity": "Medium-High",
        "exercises": [
            {
                "exercise": "Bench Press",
                "body_part": "Chest",
                "duration_min": 15,
                "calories_burned": 140
            },
            ...
        ],
        "total_calories": 200
    },
    "diet_plan": {
        "breakfast": {
            "food": "Paneer Tikka",
            "quantity_g": 190,
            "calories": 529,
            "protein": 34.0,
            "carbs": 29.0,
            "fat": 7.0
        },
        ...
    }
}
