
# 76. Custom Boolean
class Light:
    def __init__(self, state):
        self.state = state

    def __bool__(self):
        return self.state == "ON"

l = Light("ON")
print(bool(l))


# 77. Class Variable
class Employee:
    company = "Google"

e1 = Employee()
e2 = Employee()
print(e1.company, e2.company)


# 78. Destructor
class Demo:
    def __del__(self):
        print("Deleted")

d = Demo()


# 79. Hybrid Inheritance
class A:
    pass

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass

print(D.mro())


# 80. Property Validation
class Product:
    def __init__(self, price):
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value > 0:
            self._price = value

p = Product(500)
print(p.price)


# 81. Bank Transfer
class Bank:
    def __init__(self, money):
        self.money = money

    def transfer(self, other, amount):
        self.money -= amount
        other.money += amount

a = Bank(1000)
b = Bank(500)

a.transfer(b, 200)
print(a.money, b.money)


# 82. Employee Bonus
class Employee:
    def __init__(self, salary):
        self.salary = salary

    def total(self):
        return self.salary + self.salary * 0.1

print(Employee(1000).total())

