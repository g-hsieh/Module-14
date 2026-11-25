# Define the object
class Student:

    def __init__(self, first, last, code, rate):
        self.first = first
        self.last = last
        self.code = code
        self.rate = rate

    def tuition(self, credits):
        return credits * self.rate

# Main Program - execution begins here

# Instantiate the object
Student1 = Student('Grace', 'Hsieh', 'I', 6.00)
Student2 = Student('Amanda', 'Edstrom', 'O', 3.00)

# Use the object
print()
print(f"First Name: {Student1.first}")
print(f"Last Name: {Student1.last}")
print(f"Code: {Student1.code}")
print(f"Rate: ${Student1.rate:.2f}")
print(f"Tuition in district ($250 per credit hour): ${Student1.tuition(250):,.2f}")
print(f"Tuition out of district ($500 per credit hour): ${Student1.tuition(500):,.2f}")

# Use the second object
print()
print(f"First Name: {Student2.first}")
print(f"Last Name: {Student2.last}")
print(f"Code: {Student2.code}")
print(f"Rate: ${Student2.rate:.2f}")
print(f"Tuition in district ($250 per credit hour): ${Student2.tuition(250):,.2f}")
print(f"Tuition out of district ($500 per credit hour): ${Student2.tuition(500):,.2f}")