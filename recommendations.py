import json

class RecommendationsEngine:
    def __init__(self, calculator):
        self.calculator = calculator
    
    def load_recommendations(self):
        with open("recommendations.json", "r") as file:
            recommendations = json.load(file)
            return recommendations
        
    def generateRecommendations(self):
        scopes = {
            "Scope 1" : self.calculator.calculate_scope1(),
            "Scope 2" : self.calculator.calculate_scope2(),
            "Scope 3" : self.calculator.calculate_scope3()
        }

        largest_scope = max(scopes, key=scopes.get)
        
        print("RECOMMENDATIONS")
        recommendations = self.load_recommendations()
        if largest_scope == "Scope 1":
            for recommendation in recommendations[largest_scope]:
                print(recommendation)

        elif largest_scope == "Scope 2":
            for recommendation in recommendations[largest_scope]:
                print(recommendation)

        elif largest_scope == "Scope 3":
            for recommendation in recommendations[largest_scope]:
                print(recommendation)
                
        else:
            print("ERROR !!!")