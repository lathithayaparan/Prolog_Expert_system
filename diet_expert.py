
from pyswip import Prolog

class DietExpertSystem:
    def __init__(self):
        self.prolog = Prolog()
        try:
            self.prolog.consult("diet_kb.pl")
            print("Prolog KB loaded successfully.")
        except Exception as e:
            print("Error loading Prolog KB:", e)

    def get_recommendation(self, person_type, goal, gender, age):
        """Query Prolog knowledge base"""
        query = f"recommend('{person_type}', '{goal}', '{gender}', {age}, Diet, Meal, Exercise, Advice)."
        results = list(self.prolog.query(query))

        if results:
            res = results[0]
            return {
                "Diet": res["Diet"],
                "Meal": res["Meal"],
                "Exercise": res["Exercise"],
                "Advice": res["Advice"]
            }
        else:
            #  if no specific match found
            return {
                "Diet": "No specific recommendation found.",
                "Meal": "N/A",
                "Exercise": "N/A",
                "Advice": "N/A"
            }
