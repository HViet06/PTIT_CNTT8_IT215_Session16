"""
Phần 1: Phân tích và đề xuất đa giải pháp cấu hình
Trong quan hệ N-N giữa Student và Course, không thể đặt một khóa ngoại duy nhất trực tiếp ở Student hoặc Course, vì cả hai phía đều có thể liên kết với nhiều bản ghi ở phía còn lại
Do đó cần tạo bảng trung gian Enrollment:
Student 1 ───── N Enrollment N ───── 1 Course
Hai khóa ngoại phải được đặt trong bảng Enrollment:
student_id = Column(Integer, ForeignKey("students.id"))
course_id = Column(Integer, ForeignKey("courses.id"))
back_populates phải trỏ đến tên thuộc tính relationship() ở Model đối diện, không phải tên bảng database. back_populates giúp SQLAlchemy biết hai relationship() là hai phía của cùng một mối quan hệ, từ đó ORM có thể đồng bộ trạng thái giữa các object
Giải pháp 1: Sử dụng secondary
Đây là cách cấu hình trực tiếp quan hệ N-N giữa Student và Course
Bảng Enrollment được truyền vào secondary:
courses = relationship(
    "Course",
    secondary="enrollments",
    back_populates="students"
)
bảng Course:
students = relationship(
    "Student",
    secondary="enrollments",
    back_populates="courses"
)
Quannheeej N N 
Giải pháp 2: Hai quan hệ 1-N song song
Thiết lập:
Student 1 ─── N Enrollment
Course  1 ─── N Enrollment

Trong Student:
enrollments = relationship(
    "Enrollment",
    back_populates="student"
)

Trong Course:
enrollments = relationship(
    "Enrollment",
    back_populates="course"
)

Trong Enrollment:
student = relationship(
    "Student",
    back_populates="enrollments"
)

course = relationship(
    "Course",
    back_populates="enrollments"
)

So sánh
Độ ngắn gọn của code
Giải pháp 1: Ngắn gọn hơn
Giải pháp 2: Dài hơn

Lấy sinh viên từ Course
Giải pháp 1: course.students
Giải pháp 2: Phải duyệt course.enrollments

Code truy xuất
Giải pháp 1: Đơn giản
Giải pháp 2: Phải qua bảng trung gian

Độ dễ hiểu với người mới
Giải pháp 1: Có secondary nên cần hiểu thêm một tham số
Giải pháp 2: Quan hệ 1-N trực quan hơn

Truy xuất N-N
Giải pháp 1: Trực tiếp
Giải pháp 2: Gián tiếp

Mục đích sử dụng
Giải pháp 1: Phù hợp khi cần truy cập trực tiếp hai thực thể
Giải pháp 2: Phù hợp khi cần thao tác nhiều với dữ liệu Enrollment


Giải pháp 1 sử dụng secondary là lựa chọn phù hợp cho bài toán N-N đơn giản
Lý do:
Đúng bản chất quan hệ N-N
Có thể sử dụng bảng Enrollment làm bảng trung gian vật lý
Code truy xuất ngắn gọn
Có thể gọi trực tiếp

"""

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)
    courses = relationship(
        "Course",
        secondary="enrollments",
        back_populates="students"
    )


class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    students = relationship(
        "Student",
        secondary="enrollments",
        back_populates="courses"
    )


class Enrollment(Base):
    __tablename__ = "enrollments"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(
        Integer,
        ForeignKey("students.id"),
        nullable=False
    )
    course_id = Column(
        Integer,
        ForeignKey("courses.id"),
        nullable=False
    )