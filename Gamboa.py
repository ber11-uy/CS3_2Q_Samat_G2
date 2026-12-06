# Name: Giovanni Roliz S. Gamboa
# SA 4 - Class List With Attendance Checker
# Section: 9-Samat


# Container Class
class ClassList:
    def __init__(self):
        self.students = []

    # Add student to the class list
    def add(self, student):
        if self.getBy(student.class_number) is None:
            self.students.append(student)
            return True
        return False

    # Get a student using their class number
    def getBy(self, propertyValue):
        for student in self.students:
            if student.class_number == propertyValue:
                return student
        return None

    # Get all students
    def getAll(self):
        return self.students

    # Remove a student using their class number
    def removeBy(self, propertyValue):
        student = self.getBy(propertyValue)

        if student is not None:
            self.students.remove(student)
            return True
        return False

    # Count students
    def count(self):
        return len(self.students)
