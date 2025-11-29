#1.Person klassini yaratish va unga greet() metodini qo‘shish.
class Person:
    def __init__(self, ism):
        self.ism = ism
def greet(self):
        return f"Salom, mening ismim {self.ism}."
odam1 = Person("Ali")
print(odam1.greet())
#2.Calculator klassini yaratib, standart qiymat bilan metod yozish.
class Calculator:
    def __init__(self, qiymat=0):
        self.qiymat = qiymat
    def add(self, son):
        self.qiymat += son
        return self.qiymat
calc = Calculator()
print(calc.add(5))
#3.Standart qiymat qabul qiluvchi funksiya yozish (def hello(name="Foydalanuvchi")).
def hello(name="Foydalanuvchi"):
    return f"Salom, {name}!"
print(hello())
#4.Metod ichida obyektning xususiyatlarini o‘zgartirish bo‘yicha mashq bajarish.
class Car:
    def __init__(self, model, year):
        self.model = model
        self.year = year
    def updateyear(self, new_year):
        self.year = new_year
mycar = Car("Toyota", 2020)
print(mycar.year)