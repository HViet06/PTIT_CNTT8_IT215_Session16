from fastapi import FastAPI

from schemas import (
    EnrollmentCreate,
    EnrollmentResponse,
    StudentCoursesResponse
)

app = FastAPI(
    title="Course Management API"
)


@app.post(
    "/enrollments",
    response_model=EnrollmentResponse,
    status_code=201
)
def create_enrollment(data: EnrollmentCreate):
    pass


@app.get(
    "/students/{student_id}/courses",
    response_model=StudentCoursesResponse
)
def get_student_courses(student_id: int):
    pass