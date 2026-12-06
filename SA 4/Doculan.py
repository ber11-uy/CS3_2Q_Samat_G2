# Name: Kayle B. Doculan
# SA 4 - Class List With Attendance Checker
# Section: 9-Samat


# Individual Class
class Student:
    def __init__(self, class_number, first_name, last_name):
        self.class_number = class_number
        self.first_name = first_name
        self.last_name = last_name
        self.full_name = first_name + " " + last_name
        self.attendance_record = {}
        self.total_attendance_days = 0

    # Record student attendance
    def markAttendance(self, date, status):
        self.attendance_record[date] = status
        self.total_attendance_days = sum(
            1 for attendance in self.attendance_record.values()
            if attendance == "Present"
        )

    # Get student attendance
    def getAttendance(self, date):
        return self.attendance_record.get(date, "No Record")

    # Display student details
    def __str__(self):
        return str(self.class_number) + " - " + self.full_name
