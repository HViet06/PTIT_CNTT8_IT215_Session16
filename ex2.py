"""
Lỗi 1:  Quan hệ 1-1 giữa Employee và Device
employee_id = Column(Integer, ForeignKey("employees.id"))
device = relationship("Device", back_populates="employee")
employee_id chỉ có ForeignKey nhưng không có unique=True. Vì vậy database vẫn cho phép nhiều thiết bị cùng tham chiếu đến một nhân viên
Ở tầng ORM, relationship() cũng chưa có uselist=False, nên SQLAlchemy mặc định có thể xem phía Employee.device như một collection
Sửa
employee_id = Column(
    Integer,
    ForeignKey("employees.id"),
    unique=True,
    nullable=False
)
device = relationship(
    "Device",
    back_populates="employee",
    uselist=False
)

Lỗi 2 Quan hệ 1-N giữa Department và Employee
employees = relationship("Employee", back_populates="department_id")
back_populates phải trỏ tới tên của relationship ở model đối diện
sửa
employees = relationship("Employee", back_populates="department")

Lỗi 3 Quan hệ N-N giữa Employee và Project
projects = relationship("Project", back_populates="employees")
employees = relationship("Employee", back_populates="projects")
Nguyên nhân:

Code đã khai báo bảng trung gian:
employee_project = Table(
    "employee_project",
    Base.metadata,
    ...
)
nhưng hai relationship() chưa khai báo bảng trung gian bằng secondary SQLAlchemy cần biết quan hệ N-N sẽ đi qua bảng nào. Vì vậy phải thêm: secondary=employee_project
sửa
projects = relationship(
    "Project",
    secondary=employee_project,
    back_populates="employees"
)
employees = relationship(
    "Employee",
    secondary=employee_project,
    back_populates="projects"
)

"""
from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

employee_project = Table(
    "employee_project",
    Base.metadata,
    Column(
        "employee_id",
        Integer,
        ForeignKey("employees.id"),
        primary_key=True
    ),
    Column(
        "project_id",
        Integer,
        ForeignKey("projects.id"),
        primary_key=True
    )
)

class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    employees = relationship(
        "Employee",
        back_populates="department"
    )


class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    department_id = Column(
        Integer,
        ForeignKey("departments.id")
    )
    department = relationship(
        "Department",
        back_populates="employees"
    )
    device = relationship(
        "Device",
        back_populates="employee",
        uselist=False
    )
    projects = relationship(
        "Project",
        secondary=employee_project,
        back_populates="employees"
    )


class Device(Base):
    __tablename__ = "devices"
    id = Column(Integer, primary_key=True, index=True)
    serial_number = Column(
        String(50),
        unique=True,
        nullable=False
    )
    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        unique=True,
        nullable=False
    )
    employee = relationship(
        "Employee",
        back_populates="device"
    )


class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    employees = relationship(
        "Employee",
        secondary=employee_project,
        back_populates="projects"
    )