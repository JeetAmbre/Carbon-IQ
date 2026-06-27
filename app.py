import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from tkinter import messagebox
from company import Company
from activity import Activity
from calculator import EmissionCalculator
from recommendations import RecommendationsEngine
from report import ReportGenerator

root = tk.Tk()
root.title("CarbonIQ")
root.geometry("700x550")
root.resizable(False, False)

company_data = {}
activity_data = {}

title = tk.Label(
    root,
    text="CarbonIQ",
    font=("Segoe UI", 28, "bold")
)
title.pack(pady=(20, 5))

page_heading = tk.Label(
    root,
    text="Company Details",
    font=("Segoe UI", 16)
)
page_heading.pack()

company_frame = ttk.Frame(root)
activity_frame = ttk.Frame(root)
result_frame = ttk.Frame(root)

company_frame.pack(pady=25)


ttk.Label(company_frame, text="Company Name").grid(row=0,column=0,padx=10,pady=10,sticky="w")
company_name_entry = ttk.Entry(company_frame,width=35)
company_name_entry.grid(row=0,column=1,padx=10,pady=10)

ttk.Label(company_frame,text="Industry").grid(row=1,column=0,padx=10,pady=10,sticky="w")
industry_entry = ttk.Entry(company_frame,width=35)
industry_entry.grid(row=1,column=1,padx=10,pady=10)

ttk.Label(company_frame,text="Employees").grid(row=2,column=0,padx=10,pady=10,sticky="w")
employees_entry = ttk.Entry(company_frame,width=35)
employees_entry.grid(row=2,column=1,padx=10,pady=10)

ttk.Label(company_frame,text="Reporting Year").grid(row=3,column=0,padx=10,pady=10,sticky="w")
year_entry = ttk.Entry(company_frame,width=35)
year_entry.grid(row=3,column=1,padx=10,pady=10)


ttk.Label(activity_frame,text="Electricity (kWh)").grid(row=0,column=0,padx=10,pady=10,sticky="w")
electricity_entry = ttk.Entry(activity_frame,width=35)
electricity_entry.grid(row=0,column=1,padx=10,pady=10)

ttk.Label(activity_frame,text="Diesel (L)").grid(row=1,column=0,padx=10,pady=10,sticky="w")
diesel_entry = ttk.Entry(activity_frame,width=35)
diesel_entry.grid(row=1,column=1,padx=10,pady=10)

ttk.Label(activity_frame,text="Petrol (L)").grid(row=2,column=0,padx=10,pady=10,sticky="w")
petrol_entry = ttk.Entry(activity_frame,width=35)
petrol_entry.grid(row=2,column=1,padx=10,pady=10)

ttk.Label(activity_frame,text="LPG (kg)").grid(row=3,column=0,padx=10,pady=10,sticky="w")
lpg_entry = ttk.Entry(activity_frame,width=35)
lpg_entry.grid(row=3,column=1,padx=10,pady=10)

ttk.Label(activity_frame,text="Flight (km)").grid(row=4,column=0,padx=10,pady=10,sticky="w")
flight_entry = ttk.Entry(activity_frame,width=35)
flight_entry.grid(row=4,column=1,padx=10,pady=10)

ttk.Label(activity_frame,text="Train (km)").grid(row=5,column=0,padx=10,pady=10,sticky="w")
train_entry = ttk.Entry(activity_frame,width=35)
train_entry.grid(row=5,column=1,padx=10,pady=10)

ttk.Label(activity_frame,text="Waste (kg)").grid(row=6,column=0,padx=10,pady=10,sticky="w")
waste_entry = ttk.Entry(activity_frame,width=35)
waste_entry.grid(row=6,column=1,padx=10,pady=10)

result_label = tk.Label(
    result_frame,
    text="Report Generated Successfully!",
    font=("Segoe UI",18,"bold")
)
result_label.pack(pady=40)

def show_activity():
    company_data["name"] = company_name_entry.get()
    company_data["industry"] = industry_entry.get()
    company_data["employees"] = employees_entry.get()
    company_data["year"] = year_entry.get()

    company_frame.pack_forget()
    page_heading.config(text="Activity Details")
    activity_frame.pack(pady=25)


def generate_report():
    activity_data["electricity"] = electricity_entry.get()
    activity_data["diesel"] = diesel_entry.get()
    activity_data["petrol"] = petrol_entry.get()
    activity_data["lpg"] = lpg_entry.get()
    activity_data["flight"] = flight_entry.get()
    activity_data["train"] = train_entry.get()
    activity_data["waste"] = waste_entry.get()
    
    company = Company(
        company_data["name"],
        company_data["industry"],
        int(company_data["employees"]),
        int(company_data["year"])
    )

    activity = Activity(
        float(activity_data["electricity"]),
        float(activity_data["petrol"]),
        float(activity_data["diesel"]),
        float(activity_data["lpg"]),
        float(activity_data["flight"]),
        float(activity_data["train"]),
        float(activity_data["waste"])
    )
    
    calculator = EmissionCalculator(company, activity)
    recommendations = RecommendationsEngine(calculator)
    report = ReportGenerator(company, activity, calculator, recommendations)   
    
    pdf_path = filedialog.asksaveasfilename(
        title="Save CarbonIQ Report",
        defaultextension=".pdf",
        filetypes=[("PDF Files", "*.pdf")],
        initialfile="CarbonIQ_Report.pdf"
    )
    if not pdf_path:
        return

    report.report(pdf_path)
    
    messagebox.showinfo(
        "Success",
        "CarbonIQ report generated successfully!"
    )
    
    activity_frame.pack_forget()
    page_heading.config(text="Emission Summary")
    result_frame.pack(pady=50)

next_button = ttk.Button(
    company_frame,
    text="Next",
    command=show_activity
)
next_button.grid(row=4,column=1,pady=20)

submit_button = ttk.Button(
    activity_frame,
    text="Generate Report",
    command=generate_report
)
submit_button.grid(row=7,column=1,pady=20)

root.mainloop()