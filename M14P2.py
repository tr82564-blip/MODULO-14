#define the object

class Student:

    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.credits = credits

    def tuition(self):
        if self.district_code.upper() == "I":
            tuition_owed = self.credits * 250.00
        else:
            tuition_owed = self.credits * 500.00

        return tuition_owed


#main - execution begins here

# instantiate the object

student1 = Student("John", "Smith", "I", 12)
student2 = Student("David", "Brown", "O", 12)


#use the object

print(student1.first_name)
print(student1.last_name)
print(student1.district_code)
print(student1.credits)
print(student1.tuition())

print("")

print(student2.first_name)
print(student2.last_name)
print(student2.district_code)
print(student2.credits)
print(student2.tuition())