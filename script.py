# PHÂN TÍCH BÀI TOÁN

# Input:
# Danh sách students gồm các thông tin:
# id, name và status.

# Output:
# API GET /students/active trả về:
# - message
# - data là danh sách các sinh viên có status = "active"

# Điều kiện xác định sinh viên đang học:
# status == "active"

# Các bước xử lý:
# Bước 1: Tạo endpoint GET /students/active
# Bước 2: Duyệt từng sinh viên trong danh sách students
# Bước 3: Nếu status == "active" thì thêm vào danh sách kết quả
# Bước 4: Nếu danh sách kết quả rỗng thì trả về:
# {
#     "message": "Không có sinh viên đang học",
#     "data": []
# }
# Bước 5: Nếu có dữ liệu thì trả về:
# {
#     "message": "Danh sách sinh viên đang học",
#     "data": danh sách sinh viên active
# }