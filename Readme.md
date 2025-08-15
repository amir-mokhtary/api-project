# This script creates a README.md file with the provided content.
# Save this as create_readme.py and run it with: python create_readme.py

readme_content = """
# API Project: Course Selling Platform

[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/) [![MongoDB](https://img.shields.io/badge/MongoDB-6.0-brightgreen?style=flat&logo=mongodb)](https://www.mongodb.com/) [![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat&logo=python)](https://www.python.org/)

Welcome to **API Project** – a sleek, RESTful API for a dynamic **course selling platform** powered by **FastAPI** and **MongoDB**. Empower instructors to craft and curate courses, enable students to discover and dive in, and handle seamless CRUD operations for every entity. Perfect for learning backend development with a real-world twist!

> 🚀 **Minimal & Mighty**: No auth, no fuss – just pure, efficient code to get you up and running fast!

## 📋 Table of Contents
- [Project Overview](#-project-overview)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Folder Structure](#-folder-structure)
- [Installation](#-installation)
- [Running the API](#-running-the-api)
- [API Endpoints](#-api-endpoints)
- [Usage Examples](#-usage-examples)
- [Demo Video](#-demo-video)
- [Contributing](#-contributing)
- [License](#-license)

## 🧠 Project Overview
Imagine a vibrant online academy: Instructors build captivating courses, students explore and enroll effortlessly. This API brings it to life with:
- **Instructors** managing their course empire.
- **Students** browsing and joining the learning journey.
- **Enrollments** linking it all, complete with timestamps for that extra touch.

Key Relationships:
- One instructor → Many courses
- One course → Many students (via enrollments)
- One student → Many courses (via enrollments)

Designed for education and experimentation, highlighting FastAPI's lightning speed and MongoDB's scalable charm.

## ✨ Features
- **Full CRUD Power**: Create, read, update, and delete instructors, students, courses, and enrollments.
- **Smart Queries**: Fetch courses by instructor, a student's enrolled adventures, or a course's eager learners.
- **Async Magic**: Motor handles MongoDB ops without blocking, keeping things snappy.
- **Data Validation**: Pydantic ensures your inputs are spot-on.
- **Interactive Swagger Docs**: Explore endpoints live at `/docs` – no manual needed!

## 🧰 Tech Stack
- **Backend**: FastAPI (blazing-fast API building with auto-docs)
- **Database**: MongoDB (flexible NoSQL via async Motor driver)
- **Language**: Python 3.10+ (modern, clean, and powerful)
- **Tools**: Uvicorn (for serving), Pydantic (for models)

## 📂 Folder Structure

api-project/
├── main.py              
├── database.py          
├── models/              
│   ├── init.py
│   ├── course.py
│   ├── enrollment.py
│   ├── instructor.py
│   └── student.py
├── routers/             
│   ├── init.py
│   ├── course.py
│   ├── enrollment.py
│   ├── instructor.py
│   └── student.py
└── crud/                
├── init.py
├── course.py
├── enrollment.py
├── instructor.py
└── student.py


## 🔧 Installation
1. Clone this repo:
git clone https://github.com/amir-mokhtary/api-project.git
cd api-project


2. Set up a virtual environment:
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate


3. Install the essentials:
pip install fastapi uvicorn motor pydantic


4. Prep MongoDB:
- Install and fire up MongoDB (run `mongod`).
- Create a database called `course_db` (tweak `database.py` if you prefer otherwise).

## 🚀 Running the API
Launch with hot-reload for dev bliss:
uvicorn main:app --reload


- Access the API: `http://127.0.0.1:8000`
- Swagger UI (interactive docs): `http://127.0.0.1:8000/docs`
- Redoc (alternative docs): `http://127.0.0.1:8000/redoc`

Test away with Postman, curl, or the built-in docs!

## 📡 API Endpoints
Endpoints are intuitive and grouped. Dive in with your favorite API client.

### Instructors
| Method | Endpoint              | Description                  |
|--------|-----------------------|------------------------------|
| GET    | `/instructors/`       | List all instructors         |
| POST   | `/instructors/`       | Create a new instructor      |
| GET    | `/instructors/{id}`   | Fetch instructor by ID       |
| PUT    | `/instructors/{id}`   | Update instructor details    |
| DELETE | `/instructors/{id}`   | Delete an instructor         |

### Courses
| Method | Endpoint                        | Description                  |
|--------|---------------------------------|------------------------------|
| GET    | `/courses/`                     | List all courses             |
| POST   | `/courses/`                     | Create a new course          |
| GET    | `/courses/{id}`                 | Fetch course by ID           |
| PUT    | `/courses/{id}`                 | Update course info           |
| DELETE | `/courses/{id}`                 | Delete a course              |
| GET    | `/instructors/{id}/courses/`    | Get courses by instructor    |

### Students
| Method | Endpoint              | Description                  |
|--------|-----------------------|------------------------------|
| GET    | `/students/`          | List all students            |
| POST   | `/students/`          | Create a new student         |
| GET    | `/students/{id}`      | Fetch student by ID          |
| PUT    | `/students/{id}`      | Update student details       |
| DELETE | `/students/{id}`      | Delete a student             |

### Enrollments
| Method | Endpoint                    | Description                  |
|--------|-----------------------------|------------------------------|
| GET    | `/enrollments/`             | List all enrollments         |
| POST   | `/enrollments/`             | Enroll student in course     |
| DELETE | `/enrollments/{id}`         | Remove an enrollment         |
| GET    | `/students/{id}/courses/`   | Get student's courses        |
| GET    | `/courses/{id}/students/`   | Get course's students        |

## 🛠️ Usage Examples
### Create an Instructor (POST `/instructors/`)
```json
{
  "name": "Dr. AI Guru",
  "email": "guru@ai.com",
  "bio": "Master of Machine Learning"
}

Enroll a Student (POST /enrollments/)

{
  "student_id": "your_student_id",
  "course_id": "your_course_id"
}

🎥 Demo Video
Check out this quick 30-second demo: Link to your video (e.g., YouTube or Loom)
(Record a screen demo: Create instructor/course/student, enroll, and view lists.)
🤝 Contributing
Love it? Fork, branch, and PR your enhancements! Spot an issue? Open one – let's collaborate!
📄 License
Licensed under the MIT License – see LICENSE for details.

Built with ❤️ by Amir Mokhtary. Star ⭐ the repo if it sparks joy! 🚀