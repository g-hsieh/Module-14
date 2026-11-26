# Define the object
class Student:

    def __init__(self, first, last, code, credits):
        self.first = first
        self.last = last
        self.code = code
        self.credits = credits

    def tuition(self):
        rates = {
            'X': 800,   # International
            'G': 250,   # Reciprocity
            'I': 250,   # In-district
            'O': 500    # Out-of-district
        }
        rate = rates.get(self.code)

        if rate is None:
            print("District code is not found.")
            return 0

        return self.credits * rate

# Instantiate objects
Student1 = Student('Grace', 'Hsieh', 'G', 6)
Student2 = Student('Amanda', 'Edstrom', 'X', 9)
Student3 = Student('Anthony', 'Barcenas', 'I', 3)
Student4 = Student('David', 'Browere', 'O', 3)

# Display tuition owed
print()
print(f"{Student1.first} {Student1.last} owes ${Student1.tuition():,.2f}")
print()
print(f"{Student2.first} {Student2.last} owes ${Student2.tuition():,.2f}")
print()
print(f"{Student3.first} {Student3.last} owes ${Student3.tuition():,.2f}")
print()
print(f"{Student4.first} {Student4.last} owes ${Student4.tuition():,.2f}")
print()