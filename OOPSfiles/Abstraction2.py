from abc import ABC, abstractmethod
import random

class CEO(ABC):
    def __init__(self, password):
        self._ceo_secret = "Company Financials"
        self._password = password

    @abstractmethod
    def perms(self):
        pass

    def authenticate(self, password):
        return self._password == password

    def show_secret(self, password):
        if self.authenticate(password):
            return self._ceo_secret
        else:
            return "Access Denied"

    def __del__(self):
        print("CEO object destroyed")

class Manager(CEO):
    def __init__(self, password, schedule):
        super().__init__(password)
        self._manager_secret = "Manager Reports"
        self._schedule = schedule

    def perms(self):
        return "Can access employee schedule, work hour, employee list, etc"

    def get_manager_secret(self):
        return self._manager_secret

    def get_schedule(self):
        return self._schedule

    def __del__(self):
        print("Manager object destroyed")

class Employee(CEO):
    def __init__(self, password, site):
        super().__init__(password)
        self._employee_secret = "Employee Data"
        self._site = site

    def perms(self):
        return "Can access work site, employee list"

    def get_employee_secret(self):
        return self._employee_secret

    def get_site(self):
        return self._site

    def __del__(self):
        print("Employee object destroyed")

role = input("What role are you (CEO/Manager/Employee)? ")

class RealCEO(CEO):
    def perms(self):
        return "All permissions: financials, reports, schedules, employee data, etc."

CEO_PASSWORD = "Iamtheceo"
MANAGER_PASSWORD = "Manager123"
EMPLOYEE_PASSWORD = "#1employee"

if role == "CEO":
    pwd = input("Enter CEO password: ")
    ceo = RealCEO(CEO_PASSWORD)
    if ceo.authenticate(pwd):
        print(ceo.show_secret(pwd))
        print(ceo.perms())
    else:
        print("Access Denied")
    del ceo
elif role == "Manager":
    pwd = input("Enter Manager password: ")
    schedule = "9am-5pm"
    mgr = Manager(MANAGER_PASSWORD, schedule)
    if mgr.authenticate(pwd):
        print(mgr.perms())
        print("Manager Schedule:", mgr.get_schedule())
        print("Manager Secret:", mgr.get_manager_secret())
    else:
        print("Access Denied")
    del mgr
elif role == "Employee":
    pwd = input("Enter Employee password: ")
    sites = ["Site A", "Site B", "Site C", "Site D"]
    site = random.choice(sites)
    emp = Employee(EMPLOYEE_PASSWORD, site)
    if emp.authenticate(pwd):
        print(emp.perms())
        print("Employee Site:", emp.get_site())
        print("Employee Secret:", emp.get_employee_secret())
    else:
        print("Access Denied")
    del emp
else:
    print("Invalid role")