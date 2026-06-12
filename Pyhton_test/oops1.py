class Employee:
    __salary=5000


    def increment(self):
        self.__salary +=10000
        print(f"New Salary: {self.__salary}")

    def deduct(self):
        self.__salary-=5000
        print(f"New Salary: {self.__salary}")

    def get_salary(self):
        return self.__salary




s=Employee()
s.increment()
s.deduct()
s.get_salary()