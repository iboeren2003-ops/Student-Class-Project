# Student Class Project - Final GUI

## Description
This project implements the `Student` class from the UML class diagram and provides a simple graphical user interface (GUI) using Python Tkinter.

## Student Class

### Attributes
- `studentID`
- `firstName`
- `lastName`
- `email`
- `age`

### Methods
- `getDetails()`: Returns the student's information.
- `updateEmail(email)`: Updates the student's email address.

## GUI Features
- Add a student using the form.
- Display student records in a table.
- Select a student and view their details.
- Update the selected student's email address.
- Clear the form.
- Basic input validation for required fields, numeric ID/age, and email format.

## Project Files
- `student.py`: Student class implementation.
- `app.py`: Tkinter graphical user interface.

## Requirements
- Python 3.8 or later
- Tkinter (included with most standard Python installations)

No external Python packages are required.

## How to Run
1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python app.py
```

The Student Management window will open.

## Note
Student records are stored in memory while the application is running. They are not saved to a database or file.
