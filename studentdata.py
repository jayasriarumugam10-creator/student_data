class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_grade(self):
        if self.marks < 0 or self.marks > 100:
            return "Invalid Marks"
        elif self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 50:
            return "C"
        else:
            return "Needs improvement"

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())


# Creating student objects
students = [
    Student("Arun", 95),
    Student("Priya", 80),
    Student("Ravi", 60),
    Student("Kumar", 40),
    Student("Anu", 105)
]

# Display each student's result
for student in students:
    student.display()
    print("----------------")