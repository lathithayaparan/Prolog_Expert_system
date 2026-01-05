
import customtkinter as ctk
from diet_expert import DietExpertSystem

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

def calculate_bmi(weight, height):
    height_m = height / 100
    return round(weight / (height_m ** 2), 2)

def get_person_type(bmi):
    if bmi < 18.5:
        return "underweight"
    elif 18.5 <= bmi < 25:
        return "normal"
    elif 25 <= bmi < 30:
        return "overweight"
    else:
        return "obese"

def show_result():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())
        age = int(age_entry.get())
        gender = gender_var.get().lower()
        goal = goal_var.get()
        condition = condition_var.get()

        bmi = calculate_bmi(weight, height)
        person_type = get_person_type(bmi)

        system = DietExpertSystem()

        # if special condition selected
        if condition != "None":
            person_type = "special_condition"
            goal = condition.lower()

        # first attempt
        result = system.get_recommendation(person_type, goal, gender, age)

        # fallback logic: if no result found, try BMI-based recommendation
        if result["Diet"] == "No specific recommendation found.":
            fallback_goal = "weight_loss" if person_type in ["overweight", "obese"] else "maintain"
            result = system.get_recommendation(person_type, fallback_goal, gender, age)

        # display output
        output_text = (
            f"--- BMI ANALYSIS ---\n"
            f"BMI: {bmi} ({person_type})\n\n"
            f"--- DIET RECOMMENDATION ---\n{result['Diet']}\n\n"
            f"--- MEAL PLAN ---\n{result['Meal']}\n\n"
            f"--- EXERCISE PLAN ---\n{result['Exercise']}\n\n"
            f"--- AGE ADVICE ---\n{result['Advice']}"
        )

        output_box.configure(state="normal")
        output_box.delete("1.0", "end")
        output_box.insert("1.0", output_text)
        output_box.configure(state="disabled")

    except ValueError:
        output_box.configure(state="normal")
        output_box.delete("1.0", "end")
        output_box.insert("1.0", "Please enter valid numbers for height, weight, and age.")
        output_box.configure(state="disabled")

# GUI SETUP
app = ctk.CTk()
app.title("Diet Recommendation Expert System")
app.geometry("750x680")
title = ctk.CTkLabel(app, text="Diet Recommendation Expert System", font=("Helvetica", 22, "bold"))
title.pack(pady=15)

frame = ctk.CTkFrame(app)
frame.pack(pady=10, padx=20, fill="x")

# input fields
fields = [
    ("Height (cm):", "height_entry"),
    ("Weight (kg):", "weight_entry"),
    ("Age:", "age_entry")
]
for i, (label, var_name) in enumerate(fields):
    ctk.CTkLabel(frame, text=label).grid(row=i, column=0, padx=10, pady=10, sticky="e")
    entry = ctk.CTkEntry(frame, width=180)
    entry.grid(row=i, column=1, padx=10, pady=10)
    globals()[var_name] = entry

# gender
ctk.CTkLabel(frame, text="Gender:").grid(row=3, column=0, padx=10, pady=10, sticky="e")
gender_var = ctk.StringVar(value="Male")
gender_menu = ctk.CTkOptionMenu(frame, values=["Male", "Female"], variable=gender_var)
gender_menu.grid(row=3, column=1, padx=10, pady=10)

# goal
ctk.CTkLabel(frame, text="Goal:").grid(row=4, column=0, padx=10, pady=10, sticky="e")
goal_var = ctk.StringVar(value="maintain")
goal_menu = ctk.CTkOptionMenu(frame, values=["weight_loss", "weight_gain", "maintain"], variable=goal_var)
goal_menu.grid(row=4, column=1, padx=10, pady=10)

# condition
ctk.CTkLabel(frame, text="Special Condition:").grid(row=5, column=0, padx=10, pady=10, sticky="e")
condition_var = ctk.StringVar(value="None")
condition_menu = ctk.CTkOptionMenu(frame, values=["None", "Diabetic", "Hypertensive", "Heart_Patient"], variable=condition_var)
condition_menu.grid(row=5, column=1, padx=10, pady=10)

# button
generate_button = ctk.CTkButton(app, text="Get Recommendation", command=show_result, width=220, height=40, corner_radius=15)
generate_button.pack(pady=15)

# output
output_box = ctk.CTkTextbox(app, width=680, height=280, corner_radius=12, font=("Consolas", 13))
output_box.pack(padx=20, pady=10)
output_box.configure(state="disabled")

app.mainloop()
