document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('fitness-form');
    const outputDiv = document.getElementById('plan-output');

    // Main function to handle form submission
    async function generatePlan(event) {
        event.preventDefault();

        const userData = {
            age: parseInt(document.getElementById('age').value),
            gender: document.getElementById('gender').value,
            weight: parseFloat(document.getElementById('weight').value),
            height: parseFloat(document.getElementById('height').value),
            diet_pref: document.getElementById('diet_pref').value,
            challenge_days: parseInt(document.getElementById('challenge_days').value),
            location: document.getElementById('location').value.toLowerCase(),
        };

        try {
            const response = await fetch('/generate_plan', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(userData),
            });

            const result = await response.json();

            if (response.ok) {
                displayPlan(result);
            } else {
                outputDiv.innerHTML = `<p style="color:red;">Error: ${result.error || 'Something went wrong.'}</p>`;
                outputDiv.classList.remove('hidden');
            }
        } catch (error) {
            console.error("❌ Failed to fetch plan:", error);
            outputDiv.innerHTML = `<p style="color:red;">Error: Could not connect to the server. Please ensure the backend is running.</p>`;
            outputDiv.classList.remove('hidden');
        }
    }
    
    const displayPlan = (data) => {
        const { user_profile, workout_plan, diet_plan } = data;
        let totalCalories = 0, totalProtein = 0, totalCarbs = 0, totalFat = 0;

        let dietHTML = '';
        for (const [meal, details] of Object.entries(diet_plan)) {
            dietHTML += `<li><strong>${meal.charAt(0).toUpperCase() + meal.slice(1)}:</strong> ${details.food} (${details.calories} kcal)</li>`;
            totalCalories += details.calories || 0;
            totalProtein += details.protein || 0;
            totalCarbs += details.carbs || 0;
            totalFat += details.fat || 0;
        }

        const workoutHTML = workout_plan.exercises.map(ex => 
            `<li>${ex.exercise} (${ex.body_part}) - ${ex.duration_min} min (${ex.calories_burned} kcal)</li>`
        ).join('');

        outputDiv.innerHTML = `
            <h2>🎯 Your ${user_profile.challenge_days}-Day Plan</h2>
            
            <h3>👤 Your Profile</h3>
            <ul>
                <li><strong>Basal Metabolic Rate (BMR):</strong> ${user_profile.bmr} kcal/day</li>
                <li><strong>Target Daily Intake (Diet):</strong> ${user_profile.target_daily_intake} kcal</li>
            </ul>

            <h3>🏋️ Daily Workout Plan</h3>
            <p><strong>Intensity:</strong> ${workout_plan.intensity}</p>
            <ul>${workoutHTML}</ul>
            <p><strong>🔥 Total Calories Burned:</strong> ${workout_plan.total_calories} kcal</p>

            <h3>🥗 Daily Diet Plan</h3>
            <ul>${dietHTML}</ul>
            
            <h3>📊 Total Macros for the Day</h3>
            <p>
                <strong>Calories:</strong> ${totalCalories} kcal | 
                <strong>Protein:</strong> ${totalProtein}g | 
                <strong>Carbs:</strong> ${totalCarbs}g | 
                <strong>Fat:</strong> ${totalFat}g
            </p>
            <p style="margin-top:20px; font-size:0.8em; text-align:center;">
                Disclaimer: This is a generated plan. Consult a professional for personal advice.
            </p>
        `;
        outputDiv.classList.remove('hidden');
    };

    form.addEventListener('submit', generatePlan);
});
