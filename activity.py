class Activity:
    def __init__(self, electricity, petrol, diesel, lpg, flight, train, waste):
        self.electricity = electricity
        self.petrol = petrol
        self.diesel = diesel
        self.lpg = lpg
        self.flight = flight
        self.train = train
        self.waste = waste

    def display_activityInfo(self):
        print(f"""
=========================================
            ACTIVITY DATA
=========================================
Electricity (kWh) : {self.electricity}
Diesel (L)        : {self.diesel}
Petrol (L)        : {self.petrol}
LPG (kg)          : {self.lpg}
Flight (km)       : {self.flight}
Train (km)        : {self.train}
Waste (kg)        : {self.waste}
=========================================
              """)

