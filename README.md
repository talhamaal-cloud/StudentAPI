# Student API

## Project Description
This project is a simple Student REST API developed using Python, Django, and Django REST Framework.

It allows users to create, retrieve, update, and delete student records using HTTP methods.

## Technologies Used
- Python 3.13
- Django
- Django REST Framework
- SQLite Database

## Student Model
Each student has the following fields:
- ID
- Name
- Age
- Email
- Course

## API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/api/students/` | Retrieve all students |
| POST | `/api/students/` | Create a new student |
| GET | `/api/students/1/` | Retrieve a student by ID |
| PUT | `/api/students/1/` | Update a complete student record |
| PATCH | `/api/students/1/` | Update selected student fields |
| DELETE | `/api/students/1/` | Delete a student |

## How to Run the Project

1. Clone the repository:
   `git clone https://github.com/talhamaal-cloud/StudentAPI.git`

2. Open the project folder.

3. Create and activate a virtual environment:
   `py -3.13 -m venv venv`

4. Install dependencies:
   `python -m pip install django djangorestframework`

5. Apply migrations:
   `python manage.py migrate`

6. Start the server:
   `python manage.py runserver`

7. Open the API:
   `http://127.0.0.1:8000/api/students/`

## Testing
The following HTTP methods were successfully tested:
- GET
- POST
- PUT
- PATCH
- DELETE

## Author
Student API Assignment
