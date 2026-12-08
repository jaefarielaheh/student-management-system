from student import Student


class StudentManager:

    def __init__(self):
        self.students = {}

    def add_student(self, name, student_id, grade):

        if student_id in self.students:
            return False

        student = Student(name, student_id, grade)

        self.students[student_id] = student

        return True

    def get_student(self, student_id):
        return self.students.get(student_id)

    def get_all_students(self):
        return list(self.students.values())

    def delete_student(self, student_id):

        if student_id not in self.students:
            return False

        del self.students[student_id]

        return True

    def update_student(self, student_id, name, grade):

        student = self.get_student(student_id)

        if student is None:
            return False

        student.update_info(name, grade)

        return True

    def calculate_average(self):

        if not self.students:
            return None

        total = 0

        for student in self.students.values():
            total += student.grade

        return total / len(self.students)