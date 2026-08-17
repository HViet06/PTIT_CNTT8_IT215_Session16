"""
┌──────────────────┐
│     students     │
├──────────────────┤
│ PK id            │
│ full_name        │
│ status           │
└────────┬─────────┘
         │
         │ 1
         │
         │ N
┌────────▼─────────┐
│   enrollments    │
├──────────────────┤
│ PK id            │
│ FK student_id    │
│ FK course_id     │
│ enrolled_at      │
└────────┬─────────┘
         │
         │ N
         │
         │ 1
┌────────▼─────────┐
│     courses      │
├──────────────────┤
│ PK id            │
│ name             │
│ max_students     │
└──────────────────┘
Enrollment là bảng trung gian, đồng thời đóng vai trò bảng con đối với cả Student và Course
enrollments.student_id -> students.id
enrollments.course_id  -> courses.id
Cơ chế back_populates

back_populates dùng để khai báo hai relationship ở hai Model là hai phía của cùng một mối quan hệ
"""