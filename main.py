from fastapi import FastAPI

# --- PHẦN PHÂN TÍCH LỖI VÀ HƯỚNG GIẢI QUYẾT ---
# 1. PHÂN TÍCH LỖI:
#    - Lỗi 404: Route trong code là '/student', nhưng yêu cầu gọi là '/students'. FastAPI phân biệt chính xác từng ký tự (thiếu chữ 's').
#    - Lỗi nghiệp vụ: Dòng 'return students[0]' chỉ trả về phần tử đầu tiên (đối tượng sinh viên duy nhất), không phải cả danh sách.
#    - Tên endpoint: '/student' (số ít) thường dùng cho 1 cá nhân, không phù hợp khi mục tiêu là lấy danh sách tổng thể.
# 2. HƯỚNG GIẢI QUYẾT:
#    - Đổi path từ '/student' thành '/students' để khớp với yêu cầu frontend.
#    - Trả về toàn bộ biến 'students' (dạng list) thay vì trỏ vào index cụ thể [0].
# 3. CÁC BƯỚC THỰC HIỆN:
#    - Bước 1: Khai báo route với đúng path là '/students'.
#    - Bước 2: Định nghĩa hàm trả về trực tiếp danh sách students để API tự định dạng JSON.

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_students():
    return students