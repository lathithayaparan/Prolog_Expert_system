% ========================================
% Knowledge Base: diet_kb.pl
% ========================================

% ---- BMI-Based Diet Rules ----
diet(underweight, weight_gain, male, _, 'High-protein, high-calorie diet including eggs, milk, nuts, and lean meats.').
diet(underweight, weight_gain, female, _, 'High-calorie, nutrient-rich meals with dairy, fruits, and whole grains.').

diet(normal, maintain, male, _, 'Balanced meals with moderate carbs, proteins, and fats. Stay hydrated.').
diet(normal, maintain, female, _, 'Balanced diet with lean proteins, whole grains, and fresh vegetables.').

diet(overweight, weight_loss, male, _, 'Low-carb, high-protein diet with lean meat, vegetables, and salads. Avoid fast food.').
diet(overweight, weight_loss, female, _, 'Low-fat, fiber-rich diet with fruits, vegetables, and whole grains.').

diet(obese, weight_loss, male, _, 'Strict low-calorie diet with salads, boiled vegetables, and lean proteins. Avoid sugary drinks.').
diet(obese, weight_loss, female, _, 'Low-calorie diet rich in fiber and protein. Avoid fried and processed foods.').

% ---- SPECIAL CONDITIONS ----
diet(special_condition, diabetic, _, _, 'Low-sugar, high-fiber diet. Avoid sweets, white bread, and sugary drinks.').
diet(special_condition, hypertensive, _, _, 'Low-sodium, potassium-rich diet. Avoid salty foods and processed snacks.').
diet(special_condition, heart_patient, _, _, 'Heart-healthy meals with oats, olive oil, fish, and green vegetables.').

% ---- MEAL PLANS ----
meal_plan(weight_loss, 'Breakfast: oats & fruits; Lunch: grilled chicken & salad; Dinner: soup & veggies.').
meal_plan(weight_gain, 'Breakfast: milk & eggs; Lunch: rice & fish; Dinner: nuts & smoothie.').
meal_plan(maintain, 'Breakfast: toast & eggs; Lunch: rice & curry + salad; Dinner: soup & bread.').
meal_plan(diabetic, 'Breakfast: sugar-free oats; Lunch: brown rice & veggies; Dinner: soup & boiled vegetables.').
meal_plan(hypertensive, 'Breakfast: smoothie; Lunch: low-salt salad; Dinner: boiled vegetables.').
meal_plan(heart_patient, 'Breakfast: oats; Lunch: fish & veggies; Dinner: soup.').

% ---- EXERCISE PLANS ----
exercise_plan(weight_loss, '45 min brisk walk or cycling daily.').
exercise_plan(weight_gain, 'Strength training 4x/week with protein shakes.').
exercise_plan(maintain, '30 min yoga or walking daily.').
exercise_plan(diabetic, '30 min light exercise or walking daily.').
exercise_plan(hypertensive, 'Light yoga or low-intensity workouts.').
exercise_plan(heart_patient, 'Supervised low-intensity cardio.').

% ---- AGE ADVICE ----
age_advice(Age, Advice) :-
    Age < 18, Advice = 'Include more calcium and protein for growth.'.
age_advice(Age, Advice) :-
    Age >= 18, Age =< 40, Advice = 'Maintain balanced nutrients and stay active daily.'.
age_advice(Age, Advice) :-
    Age > 40, Advice = 'Reduce fatty food and salt intake; focus on heart-healthy diet.'.

% ---- MAIN RECOMMENDATION RULE ----
recommend(PersonType, Goal, Gender, Age, Diet, Meal, Exercise, Advice) :-
    diet(PersonType, Goal, Gender, Age, Diet),
    meal_plan(Goal, Meal),
    exercise_plan(Goal, Exercise),
    age_advice(Age, Advice).
