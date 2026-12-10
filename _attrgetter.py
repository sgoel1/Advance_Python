from operator import attrgetter

class Employee:
    def __init__(self, name):
        self.name = name


class Company:
    def __init__(self, name, address, employee):
        self.name = name
        self.address = address
        self.employee = employee

    def __repr__(self):
        return self.name + self.address + self.employee.name


company = [Company("abc", "abc road, 70891", Employee("Abhishek")),
           Company("def", "def road, 70891", Employee("Suresh")),
           Company("ghi", "ghi road, 70891", Employee("Rajeev")),
           Company("jkl", "jkl road, 70891", Employee("Adi")),
           Company("mno", "mno road, 70891", Employee("Rohan"))
           ]


print(sorted(company, key=attrgetter("employee.name")))

