from fastapi import FastAPI
app = FastAPI()

@app.get('/about')
def about():
    return{
        "Student_name" : "Jaisleen Kour",
        "Course" : "FastAPI",
        "Topic" : "First API Assignment",
        "Status" : "Learning"
    }

@app.get('/trainer')
def trainer():
    return{
        "Name" : "Hemanth",
        "Role" : "Trainer",
        "Subject" : "FastAPI"
    }
    
@app.get('/courses')
def courses():
    return{
        [
            {
                "Id" : 1,
                "Name" : "Python Basic",
                "Duration" : "1 week"
            },
            {
                "Id" : 2,
                "Name" : "FastAPI",
                "Duration" : "2 weeks"
            },
            {
                "Id" : 3,
                "Name" : "SQL Basics",
                "Duration" : "1 week"
            }
        ]
    }

@app.get('/students')
def students():
    return{
        [
            {
                "Id" : 1,
                "Name" : "Akhil",
                "Course" : "Python",
                "City" : "Hyderabad"
            },
            {
                "Id" : 2,
                "Name" : "Sai",
                "Course" : "FastAPI",
                "City" : "Vijaywada"
            }
        ]
    }

@app.get('/college')
def college():
    return{
        "College_name" : "MIET",
        "Location" : "Jammu",
        "Department" : "Computer Science",
        "Current_module" : "FastAPI Basics"
    }

@app.get('/technologies')
def tech():
    return{
        "Python",
        "FastAPI",
        "JSON",
        "HTTP",
        "REST API"
    }

@app.get('/courses/{course_id}')
def get_courses_by_id(course_id: str):
    return{
        "Course_id" : course_id,
        "Message" : "Learning Dynamic URL"
    }

@app.get('/books/{book_id}/author/{author_id}')
def book_by_author(book_id: int, author_id: int):
    return{
        "Book_id" : book_id,
        "Author_id": author_id
    }

@app.get('/students/{student_id}/courses/{course_name}')
def student_by_courses(student_id: int, course_name: str):
    return{
        "Student_id" : student_id,
        "Course_id" : course_name
    }