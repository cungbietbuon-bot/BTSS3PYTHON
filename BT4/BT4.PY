print("=== HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ===")
while True:
    so_nhan_su = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    
    if so_nhan_su <= 0:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập số lớn hơn 0.\n")
    else:
        print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {so_nhan_su} nhân sự mới!")
        break
print("=== CHƯƠNG TRÌNH KẾT THÚC ===")