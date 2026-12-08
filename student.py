class Student:

    def __init__(self, name, student_id, grade):
        self.name = name
        self.student_id = student_id
        self.grade = grade

    def update_info(self, name, grade):
        self.name = name
        self.grade = grade

    def display_info(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Grade:", self.grade)
        print("-" * 30)