class Student:
    passing_marks = 40

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def result(self):
        if self.marks >= Student.passing_marks:
            print(self.name, "Passed")
        else:
            print(self.name, "Failed")

    @classmethod
    def update_passing_marks(cls, new_marks):
        cls.passing_marks = new_marks

    @staticmethod
    def grade_category(marks):
        if marks >= 80:
            return "A"
        elif marks >= 60:
            return "B"
        else:
            return "C"


s1 = Student("Siva", 85)
s2 = Student("Raj", 45)

print("Grade:", Student.grade_category(s1.marks))
s1.result()

Student.update_passing_marks(50)

print("Grade:", Student.grade_category(s2.marks))
s2.result()