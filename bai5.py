lua_chon = 0

while True:

    print(
        "==== MENU ====\n"
        "1. Nhập dữ liệu và xem báo cáo thống kê\n"
        "2. Xem hướng dẫn sử dụng\n"
        "3. Thoát chương trình\n"
    )

    lua_chon = int(input("Nhập lựa chọn của bạn : "))

    if lua_chon == 3:
        break

    elif lua_chon == 1:

        so_cn = int(input("Nhập số lượng chi nhánh : "))

        while so_cn < 0:
            print("Số chi nhánh không hợp lệ . Vui lòng nhập lại !")
            so_cn = int(input("Nhập số lượng chi nhánh : "))

        if so_cn == 0:
            print("Không có chi nhánh nào !")

        else:

            bao_cao = ""
            ds_nho = ""
            co_lop_it = False

            lon_nhat = -1
            ten_max = "Không có"

            for cn in range(so_cn):

                print(f"Chi nhánh {cn+1} : ")

                so_lop = int(input(f"Nhập số lượng lớp học chi nhánh {cn+1}: "))

                while so_lop < 0:
                    print("Lớp học của từng chi nhánh không hợp lệ . Vui lòng nhập lại !")
                    so_lop = int(input(f"Nhập số lượng lớp học chi nhánh {cn+1}: "))

                tong = 0

                for lop in range(so_lop):

                    si_so = int(input(f"Nhập số lượng sinh viên lớp {lop+1} - Chi nhánh {cn+1}: "))

                    while si_so < 0:
                        print("Số học viên của 1 lớp không thể là số âm . Vui lòng nhập lại !")
                        si_so = int(input(f"Nhập số lượng sinh viên lớp {lop+1} - Chi nhánh {cn+1}: "))

                    tong += si_so

                    if si_so < 10:
                        co_lop_it = True
                        ds_nho += f"Lớp {lop+1} - Chi nhánh {cn+1} - {si_so} học viên\n"

                bao_cao += f"\nTổng số sinh viên của chi nhánh {cn+1} : {tong}"

                if tong > lon_nhat:
                    lon_nhat = tong
                    ten_max = f"Chi nhánh {cn+1}"

            print("\n--- KẾT QUẢ ---")
            print(bao_cao)
            print(f"\nChi nhánh có tổng số học viên cao nhất : {ten_max}")

            if co_lop_it:
                print(f"\nDanh sách các lớp có sĩ số dưới 10 học viên :\n{ds_nho}")
            else:
                print("\nKhông có lớp nào dưới 10 học viên")

    elif lua_chon == 2:

        print("--- CHỨC NĂNG 2: HƯỚNG DẪN SỬ DỤNG ---")
        print("1. Nhập số lượng chi nhánh.")
        print("2. Nhập số lớp của từng chi nhánh.")
        print("3. Nhập sĩ số từng lớp (không nhập số âm).")
        print("4. Hệ thống tự tính tổng học viên từng chi nhánh.")
        print("5. Tìm chi nhánh đông nhất.")
        print("6. Cảnh báo lớp dưới 10 học viên.")

    else:
        print("Lựa chọn không hợp lệ , vui lòng nhập lại ")

print("--- KẾT THÚC CHƯƠNG TRÌNH ---")