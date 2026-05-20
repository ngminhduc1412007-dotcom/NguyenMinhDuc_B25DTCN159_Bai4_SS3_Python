# input nhận vào số lượng nhân viên mới ép kiểu int cho input
# output hiển thị lỗi nếu nhập sai vào thành công nếu nhập đúng
# 2 giải pháp là dùng while có dùng biến cờ hoặc dùng while kết hợp 
# với điều kiện TRUE

# chọn cách 2 vì ngắn gọn hơn và dễ hiểu, trực quan hơn
#code hoàn thiện
print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")
while True:
    new_employees_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    if new_employees_count <= 0:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.")
    else:
        print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {new_employees_count} nhân sự mới!")
        break
print("--- CHƯƠNG TRÌNH KẾT THÚC ---")