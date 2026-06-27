import json

class EmissionCalculator:
    def __init__(self, company, activity):
        self.company = company
        self.activity = activity
    
    def load_emissionFactors(self):
        with open("emission_factors.json", "r") as file:
            factors = json.load(file)
            return factors
        
    def calculate_scope1(self):
        factors = self.load_emissionFactors()
        diesel_factor = factors["scope1"]["diesel"]
        petrol_factor = factors["scope1"]["petrol"]
        lpg_factor = factors["scope1"]["lpg"]

        diesel_emission = self.activity.diesel * diesel_factor
        petrol_emission = self.activity.petrol * petrol_factor
        lpg_emisson = self.activity.lpg * lpg_factor

        scope1_emission = diesel_emission + petrol_emission + lpg_emisson
        return scope1_emission

    def calculate_scope2(self):
        factors = self.load_emissionFactors()
        electricity_factor = factors["scope2"]["electricity"]

        electricity_emission = self.activity.electricity * electricity_factor

        scope2_emission = electricity_emission
        return scope2_emission
    
    def calculate_scope3(self):
        factors = self.load_emissionFactors()
        flight_factor = factors["scope3"]["flight"]
        train_factor = factors["scope3"]["train"]
        waste_factor = factors["scope3"]["waste"]

        flight_emission = self.activity.flight * flight_factor
        train_emission = self.activity.train * train_factor
        waste_emisson = self.activity.waste * waste_factor

        scope3_emission = flight_emission + train_emission + waste_emisson
        return scope3_emission
    
    def emission_summary(self):
        total_emissions = self.calculate_scope1() + self.calculate_scope2() + self.calculate_scope3()
        scope1_percent = (self.calculate_scope1()/total_emissions)*100
        scope2_percent = (self.calculate_scope2()/total_emissions)*100
        scope3_percent = (self.calculate_scope3()/total_emissions)*100
        
        scopes = {
            "Scope 1" : scope1_percent,
            "Scope 2" : scope2_percent,
            "Scope 3" : scope3_percent
        }

        largest_scope = max(scopes, key=scopes.get)
        largest_value = scopes[largest_scope]

        return{
        "Scope1 Percent": round(scope1_percent, 2),
        "Scope2 Percent": round(scope2_percent, 2),
        "Scope3 Percent": round(scope3_percent, 2),
        "Total Emissions": total_emissions,
        "Largest Scope": largest_scope
    }
        
    def display_emission_summary(self):
        summary = self.emission_summary()

        print(f"""
=========================================
        EMISSION SUMMARY
=========================================

Scope 1 : {self.calculate_scope1()} kg CO₂e
Scope 2 : {self.calculate_scope2()} kg CO₂e
Scope 3 : {self.calculate_scope3()} kg CO₂e

-----------------------------------------

TOTAL EMISSIONS

{summary["Total Emissions"]} kg CO₂e

Largest Contributor

{summary["Largest Scope"]}

=========================================
""")