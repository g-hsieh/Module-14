# Define the object
class Student:

    def __init__(self, first, last, code, credits):
        self.first = first
        self.last = last
        self.code = code
        self.credits = credits

    def tuition(self):
        if self.code == 'I':      # In-district
            rate = 250
        elif self.code == 'O':    # Out-of-district
            rate = 500
        else:
            print("District code is not found.")
            return 0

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