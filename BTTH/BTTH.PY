while True:
    so_nv = int(input("Nhập số lượng nhân viên: "))

    for i in range(so_nv):
        print("\nNhân viên", i + 1)

        ten = input("Tên nhân viên: ")
        ngay_cong = int(input("Số ngày đi làm: "))

        print("\n--- THÔNG TIN ---")
        print("Tên:", ten)
        print("Ngày công:", ngay_cong)

    if ngay_cong >= 20:
        print("Đánh giá: Nhân viên chuyên cần tốt")
    else:
        print("Đánh giá: Cần cải thiện chuyên cần")

    chon = input("\nTiếp tục chương trình? (y/n): ")

    if chon == "n":
        print("Chương trình kết thúc")
        break