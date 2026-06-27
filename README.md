# CarbonIQ – Carbon Accounting & Emissions Reporting System

## Overview

CarbonIQ is a desktop-based Carbon Accounting System developed in Python to estimate greenhouse gas (GHG) emissions for an organization. The application enables users to enter company information and operational activity data, calculate emissions across Scope 1, Scope 2 and Scope 3, generate reduction recommendations, visualize emissions through charts, and export a professional PDF report.

The project follows a modular Object-Oriented Programming (OOP) architecture, separating data management, calculations, recommendations, reporting, and the graphical user interface into independent modules.

---

## Features

### Company Information Management

* Store company profile information
* Company Name
* Industry
* Number of Employees
* Reporting Year

### Activity Data Collection

Collect operational data including:

* Electricity Consumption (kWh)
* Diesel Consumption (L)
* Petrol Consumption (L)
* LPG Consumption (kg)
* Business Flight Distance (km)
* Train Travel Distance (km)
* Waste Sent to Landfill (kg)

---

## Greenhouse Gas Emission Calculation

The application calculates emissions across the three GHG Protocol scopes.

### Scope 1

Direct emissions:

* Diesel
* Petrol
* LPG

### Scope 2

Indirect energy emissions:

* Purchased Electricity

### Scope 3

Other indirect emissions:

* Business Flights
* Rail Travel
* Waste Disposal

Emission calculations are performed using emission factors stored externally in a JSON configuration file, making the system easy to maintain and extend.

---

## Intelligent Recommendation Engine

One of CarbonIQ's key features is its built-in Recommendation Engine.

After calculating emissions, the software:

* Identifies the largest contributing emission scope
* Suggests practical strategies to reduce emissions
* Generates recommendations tailored to the company's emission profile

This transforms the application from a simple calculator into a basic decision-support tool.

---

## Professional PDF Report Generation

CarbonIQ automatically generates a comprehensive PDF report including:

* Company Profile
* Activity Data
* Emission Summary
* Scope-wise Carbon Footprint
* Percentage Contribution of each Scope
* Emission Distribution Pie Chart
* Sustainability Recommendations
* Report Conclusion

The user can choose the save location through a graphical file picker.

---

## Data Visualization

The generated report includes:

* Pie Chart representing Scope 1, Scope 2 and Scope 3 contribution
* Professionally formatted tables
* Structured report layout
* Clean typography and styling

---

## Graphical User Interface

CarbonIQ features a multi-page desktop GUI built using Tkinter.

### Page 1

Company Details

### Page 2

Activity Data

### Page 3

Emission Summary & Report Generation

The application allows users to navigate through pages seamlessly while preserving entered data.

---

## Project Structure

```text
CarbonIQ/
│
├── app.py                     # GUI Application Entry Point
├── company.py                 # Company Class
├── activity.py                # Activity Class
├── calculator.py              # Emission Calculations
├── recommendations.py         # Recommendation Engine
├── report.py                  # PDF Generation
├── emissionFactors.json       # Emission Factors Database
├── recommendations.json       # Recommendations Database
├── main.py                    # Prodcution File 
├── requirements.txt           # Requirements File
```

---

## Technologies Used

* Python
* Object-Oriented Programming (OOP)
* Tkinter
* ReportLab
* Matplotlib
* JSON
* File Handling

---

## Object-Oriented Design

The application is designed using a modular architecture.

### Company

Stores company information.

### Activity

Stores operational activity data.

### EmissionCalculator

Performs Scope 1, Scope 2 and Scope 3 emission calculations.

### RecommendationsEngine

Analyzes emission results and generates reduction recommendations.

### ReportGenerator

Produces a professional PDF report with tables and charts.

---

## Workflow

```text
User Input (GUI)

        ↓

Company Object

        ↓

Activity Object

        ↓

Emission Calculator

        ↓

Recommendation Engine

        ↓

PDF Report Generation

        ↓

Professional Carbon Emissions Report
```

---

## Learning Outcomes

This project demonstrates practical implementation of:

* Object-Oriented Programming
* Modular Software Design
* JSON Data Management
* GUI Development with Tkinter
* Data Visualization
* PDF Report Generation
* File Dialogs and User Interaction
* Python Package Integration

---

## Future Improvements

Potential future enhancements include:

* Database Integration (SQLite/PostgreSQL)
* User Authentication
* Historical Report Storage
* Excel Import/Export
* Support for Additional Emission Sources
* ESG Dashboard
* Cloud Deployment
* Web-based Version using Flask or Django
* AI-powered Emission Reduction Suggestions

---

## Author

**Jeet Ambre**

CarbonIQ was developed as an academic and portfolio project to demonstrate the practical application of Python in sustainability reporting, carbon accounting, and software engineering.
