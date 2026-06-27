from company import Company
from activity import Activity
from calculator import EmissionCalculator
from recommendations import RecommendationsEngine
from report import ReportGenerator

print(f"""
==========================================
       Carbon Accounting System
==========================================
""")

company_name = input("Enter Company Name:\n>")
industry = input("Enter Industry:\n>")
employees = int(input("Enter Number of Employees:\n>"))
reporting_year = int(input("Enter Reporting Year:\n>"))

company = Company(company_name, industry, employees, reporting_year)
company.display_companyInfo()

electricity = int(input("Electricity Consumption (kWh):\n>"))
diesel = int(input("Diesel Consumption (L):\n>"))
petrol = int(input("Petrol Consumption (L):\n>"))
lpg = int(input("LPG Consumption (kg):\n>"))
flight = int(input("Business Flight Distance (km):\n>"))
train = int(input("Train Distance (km):\n>"))
waste = int(input("Waste Sent to Landfill (kg):\n>"))

activity = Activity(electricity, petrol, diesel, lpg, flight, train, waste)
activity.display_activityInfo()

calculator = EmissionCalculator(company, activity)
calculator.emission_summary()
calculator.display_emission_summary()

reommendations = RecommendationsEngine(calculator)
reommendations.generateRecommendations()

report_pdf = ReportGenerator(company, activity, calculator, reommendations)
report_pdf.report()
