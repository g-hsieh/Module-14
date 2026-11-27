# Define the object
class Student:

    def __init__(self, first, last, code, credits):
        self.first = first
        self.last = last
        self.code = code
        self.credits = credits

    def tuition(self):
        rates = {
            'I': 250,  # In-district
            'O': 500   # Out-of-district
        }

        if self.code not in rates:
            print("District code not found. Applying out-of-district rate.")
            rate = 500
        else:
            rate = rates[self.code]

        return self.credits * rate

# Instantiate objects
Student1 = Student('Grace', 'Hsieh', 'I', 6)
Student2 = Student('Amanda', 'Edstrom', 'O', 6)
Student3 = Student('Anthony', 'Barcenas', 'B', 3)

# Display tuition owed
print()
print(f"{Student1.first} {Student1.last} owes ${Student1.tuition():,.2f}")
print(f"{Student2.first} {Student2.last} owes ${Student2.tuition():,.2f}")
print()
print(f"{Student3.first} {Student3.last} owes ${Student3.tuition():,.2f}")