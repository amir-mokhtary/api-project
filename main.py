from fastapi import FastAPI
from routers.instructor import router as instructor_router
from routers.student import router as student_router
from routers.course import router as course_router, instructor_router as instructor_courses_router
from routers.enrollment import router as enrollment_router, student_courses_router, course_students_router

app = FastAPI(title="Course Selling API")

app.include_router(instructor_router)
app.include_router(student_router)
app.include_router(course_router)
app.include_router(enrollment_router)
app.include_router(instructor_courses_router)  
app.include_router(student_courses_router)     
app.include_router(course_students_router)