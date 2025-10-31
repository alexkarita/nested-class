class Company:
    class Employee:
        def __init__(self, name, position):
            self.name = name
            self.position = position

        def get_details(self):
            return f"{self.name}, {self.position}"  

    def __init__(self, company_name):
        self.company_name = company_name
        self.employees = []

    def add_employee(self, name, position):
        new_employee = self.Employee(name, position)
        self.employees.append(new_employee)

    def list_employees(self):     
        return [employee.get_details() for employee in self.employees]


# Creating a company object
company1= Company("Pizza Inn")
company2= Company("Burger House")

# Adding employees
company1.add_employee("Karita", "Manager")
company1.add_employee("Faith", "Chef")
company1.add_employee("Symon", "Waiter")

company2.add_employee("John", "Manager")
company2.add_employee("Doe", "Chef")


# Displaying all employees
for employee in company2.list_employees():
    print(employee)
