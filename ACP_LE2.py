print("---------------------------------")
print("Student Records Management System")
print("---------------------------------")
print("")

#Student Section
class Student:
    def __init__(self, student_id, student_name, email, grades=None, courses=None):
        self.id_name = (student_id, student_name)
        self.email = email
        self.grades = grades or {}
        self.courses = courses or set()     

    def __str__(self):
        return (f"ID: {self.id_name[0]}, Name: {self.id_name[1]}, "
                f"Email: {self.email}, "
                f"Grades: {self.grades}, "
                f"Courses: {list(self.courses)}")

#Student Records Section
class StudentRecords:
    def __init__(self):
        self.students = []

    #Adding Student
    def add_student(self, student_id, student_name, email, grades=None, courses=None):
        self.students.append(Student(student_id, student_name, email, grades, courses))
        return "Student added successfully"
    
    #Updating Student
    def update_student(self, student_id, email=None, grades=None, courses=None):
        for s in self.students:
            if s.id_name[0] == student_id:
                if email: s.email = email
                if grades: s.grades.update(grades)
                if courses: s.courses.update(courses)
                return "Student updated"
        return "Student not found"

    #Deleting Student
    def delete_student(self, student_id):
        for s in self.students:
            if s.id_name[0] == student_id:
                self.students.remove(s)
                return "Student deleted successfully"
        return "Student not found"
    
    def enroll_course(self, student_id, course):
        for s in self.students:
            if s.id_name[0] == student_id:
                s.courses.add(course)
                return f"Enrolled in {course}!"
        return "Student not found"

    #Searching Student
    def search_student(self, student_id):
        for s in self.students:
            if s.id_name[0] == student_id:
                return str(s)
        return "Student not found"

#Printing Section
if __name__ == "__main__":
    records = StudentRecords()

    print(records.add_student(1, "JehAr", "jehar@gmail.com", {"Programming": 90}, {"Programming"}))
    print(records.add_student(2, "Yunik", "yunik@gmail.com"))

    print(records.search_student(1))

    print(records.update_student(1, grades={"Filipino": 85}))
    print(records.search_student(1))

    print(records.enroll_course(2, "English"))
    print(records.search_student(2))

    print(records.delete_student(2))
    print(records.search_student(2))
