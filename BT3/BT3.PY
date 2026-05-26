print("===== KIOSK NHẬP LIỆU NHÂN SỰ =====")

for i in range(3):
    print("\nNhập thông tin nhân viên", i + 1)
    ma_nv = input("Mã nhân viên: ").strip()
    ten_nv = input("Họ tên nhân viên: ").strip()
    phong_ban = input("Phòng ban: ").strip()

    if ma_nv == "" or ten_nv == "":
        print("LỖI: Không được để trống mã nhân viên hoặc họ tên!")
        continue

    print("\n----- HỒ SƠ NHÂN SỰ -----")
    print("Mã nhân viên :", ma_nv)
    print("Họ tên       :", ten_nv)
    print("Phòng ban    :", phong_ban)
    print("-------------------------")

print("\nĐã nhập xong danh sách nhân sự.")