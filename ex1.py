"""
Lỗi 1: Quan hệ 1-1 giữa Student và Profile
student_id = Column(Integer, ForeignKey("students.id"))
profile = relationship("Profile", back_populates="student")
Ở tầng database, Profile.student_id chỉ là ForeignKey, nhưng không có unique=True
Tức là nhiều bản ghi profiles có thể cùng trỏ đến một student_id
Sửa: 
student_id = Column(
    Integer,
    ForeignKey("students.id"),
    unique=True,
    nullable=False
)

profile = relationship(
    "Profile",
    back_populates="student",
    uselist=False
)

Lỗi 2: Quan hệ 1-N giữa Department và Student
students = relationship("Student", back_populates="department_id")
department = relationship("Department", back_populates="students")
back_populates phải tham chiếu đến tên thuộc tính relationship ở model phía đối diện
Ở Student, relationship có tên department chứ không phải department_id
department_id là một column chứa khóa ngoại, không phải relationship
sửa 
students = relationship("Student", back_populates="department")
department_id = Column(Integer, ForeignKey("departments.id"))

Lỗi 3:Quan hệ N-N giữa Student và Course
courses = relationship("Course", back_populates="students")
students = relationship("Student", back_populates="courses")
Quan hệ N-N phải cho SQLAlchemy biết bảng trung gian nào được sử dụng nhưng hai relationship() lại không sử dụng bảng student_course,back_populates vẫn cần giữ để thiết lập quan hệ hai chiều
sửa
courses = relationship(
    "Course",
    secondary=student_course,
    back_populates="students"
)
students = relationship(
    "Student",
    secondary=student_course,
    back_populates="courses"
)
"""

from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base


student_course = Table(
    "student_course",
    Base.metadata,
    Column(
        "student_id",
        Integer,
        ForeignKey("students.id"),
        primary_key=True
    ),
    Column(
        "course_id",
        Integer,
        ForeignKey("courses.id"),
        primary_key=True
    )
)


class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    students = relationship(
        "Student",
        back_populates="department"
    )


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    department_id = Column(
        Integer,
        ForeignKey("departments.id")
    )
    department = relationship(
        "Department",
        back_populates="students"
    )
    profile = relationship(
        "Profile",
        back_populates="student",
        uselist=False
    )
    courses = relationship(
        "Course",
        secondary=student_course,
        back_populates="students"
    )


class Profile(Base):
    __tablename__ = "profiles"
    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String(255))
    student_id = Column(
        Integer,
        ForeignKey("students.id"),
        unique=True,
        nullable=False
    )
    student = relationship(
        "Student",
        back_populates="profile"
    )


class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    students = relationship(
        "Student",
        secondary=student_course,
        back_populates="courses"
    )