# Define the object
class Employee:

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'

    def bonus(self, rate):
        b = float(rate) * float(self.pay)
        return b

# Main Program - execution begins here

# Instantiate the object
Employee1 = Employee('Grace', 'Hsieh', 15000.00)

# Use the object
print()
print(f"Email: {Employee1.email}")
print(f"First Name: {Employee1.first}")
print(f"Last Name: {Employee1.last}")
print(f"Pay: ${Employee1.pay:,.2f}")
print(f"Bonus (10%): ${Employee1.bonus(0.10):,.2f}")
print(f"Bonus (20%): ${Employee1.bonus(0.20):,.2f}")