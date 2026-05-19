

# 1. Phân tích Input/Output
# Input:
# - Người dùng nhập số lượng nhân sự mới bằng bàn phím
# - Dữ liệu nhập từ input() có kiểu string
# - Cần ép kiểu sang int để kiểm tra điều kiện

# Điều kiện hợp lệ:
# - Phải là số nguyên lớn hơn 0

# Output:
# - Nếu nhập số <= 0:
#   Hiển thị thông báo lỗi và yêu cầu nhập lại
#
# - Nếu nhập số > 0:
#   Hiển thị thông báo ghi nhận thành công


# 2. Đề xuất 2 giải pháp

# Giải pháp 1: Dùng while True
#
# Ý tưởng:
# - Tạo vòng lặp vô hạn
# - Nếu dữ liệu hợp lệ thì dùng break để thoát
#
# Ưu điểm:
# - Code ngắn gọn
# - Dễ triển khai
#
# Nhược điểm:
# - Người mới học có thể hơi khó hiểu


# Giải pháp 2: Dùng biến điều kiện
#
# Ý tưởng:
# - Tạo biến kiểm soát như is_valid = False
# - Khi dữ liệu hợp lệ thì đổi thành True
#
# Ưu điểm:
# - Dễ đọc
# - Gần với ngôn ngữ tự nhiên
#
# Nhược điểm:
# - Code dài hơn



# 4. Chốt giải pháp
#
# Chọn giải pháp while True vì:
# - Ngắn gọn
# - Phổ biến
# - Phù hợp với bài toán nhập lại liên tục




print("HE THONG KHAI BAO NHAN SU")

while True:


    new_employee_count = int(
        input("Vui long nhap so luong nhan su moi trong thang nay: ")
    )


    if new_employee_count <= 0:

        print("LOI: So luong nhan su phai lon hon 0")
        print("Vui long nhap lai\n")

    else:

        print("Ghi nhan thanh cong")
        print("So luong nhan su moi:", new_employee_count)

        break


print("Chuong trinh ket thuc")