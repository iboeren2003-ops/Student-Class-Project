class Student:
    """Represents a student using the attributes from the class diagram."""

    def __init__(self, studentID, firstName, lastName, email, age):
        self.studentID = studentID
        self.firstName = firstName
        self.lastName = lastName
        self.email = email
        self.age = age

    def getDetails(self):
        return (
            f"Student ID: {self.studentID}\n"
            f"Name: {self.firstName} {self.lastName}\n"
            f"Email: {self.email}\n"
            f"Age: {self.age}"
        )

    def updateEmail(self, email):
        self.email = email
