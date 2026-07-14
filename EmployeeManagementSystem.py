class Employee:

    def __init__(self, emp_id, name, department, salary, experience):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary
        self.experience = experience

    def get_bonus(self):

        if self.salary < 30000:
            bonus = self.salary * 0.20
        elif self.salary < 50000:
            bonus = self.salary * 0.15
        elif self.salary < 70000:
            bonus = self.salary * 0.10
        else:
            bonus = self.salary * 0.05

        return bonus

    def show_details(self):

        bonus = self.get_bonus()
        total = self.salary + bonus

        print(" Employee Details ")
        print("ID         :", self.emp_id)
        print("Name       :", self.name)
        print("Department :", self.department)
        print("Experience :", self.experience, "Years")
        print("Salary     :", self.salary)
        print("Bonus      :", bonus)
        print("Total Pay  :", total)


emp1 = Employee(101, "Vaneet", "HR", 25000, 2)
emp2 = Employee(102, "Tanvir", "IT", 55000, 5)
emp3 = Employee(103, "Rupinder", "Finance", 80000, 8)

emp1.show_details()
emp2.show_details()
emp3.show_details()