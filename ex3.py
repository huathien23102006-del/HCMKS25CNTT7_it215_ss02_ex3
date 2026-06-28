"""
    Phần 1: Báo cáo phân tích

    1. Input của bài toán là gì?

    Input là danh sách sinh viên có sẵn:

    students = [
        {"id": 1, "name": "An", "status": "active"},
        {"id": 2, "name": "Binh", "status": "inactive"},
        {"id": 3, "name": "Cuong", "status": "active"},
        {"id": 4, "name": "Dung", "status": "pending"}
    ]

    API nhận request:

    GET /students/active

    Không có:

    path parameter
    query parameter
    request body

    2. Output mong muốn là gì?

    Nếu có sinh viên đang học:

    {
        "message": "Danh sách sinh viên đang học",
        "data": [
            {
                "id": 1,
                "name": "An",
                "status": "active"
            },
            {
                "id": 3,
                "name": "Cuong",
                "status": "active"
            }
        ]
    }

    Nếu không có sinh viên active:

    {
        "message": "Không có sinh viên đang học",
        "data": []
    }

    3. Điều kiện xác định sinh viên đang học

    Sinh viên đang học khi:

    student["status"] == "active"

    4. Các bước xử lý API

    Bước 1:

    Nhận request GET /students/active

    Bước 2:

    Duyệt danh sách students

    Bước 3:

    Lọc các sinh viên có status = active

    Bước 4:

    Kiểm tra kết quả:
    Có dữ liệu → trả danh sách
    Không có dữ liệu → trả message và data rỗng

    Bước 5:

    Trả response dạng JSON
"""

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_active_students():
    active_students = []

    for student in students:
        if student["status"] == "active":
            active_students.append(student)

    if len(active_students) == 0:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }