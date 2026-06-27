class Company:
    def __init__(self, company_name, industry, employees, reporting_year):
        self.company_name = company_name
        self.industry = industry
        self.employees = employees
        self.reporting_year = reporting_year

    def display_companyInfo(self):
        print(f"""
=========================================
        COMPANY INFORMATION
=========================================
Company Name    : {self.company_name}
Industry        : {self.industry}
Employees       : {self.employees}
Reporting Year  : {self.reporting_year}
=========================================
        """)