
"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het


MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì 'trống'."""
    return ", ".join(ds) if ds else "trống"


def doc_so_nguyen(prompt):
    """Đọc số nguyên, không hợp lệ thì báo lỗi."""
    return int(input(prompt).strip())


def main():
    """Vòng lặp menu chính của VoltGo."""

    tram = TramSac()
    lich = LichSac()

    print(MENU)

    while True:
        try:
            choice = input("Chọn chức năng (0-10): ").strip()

            # 0. Thoát chương trình
            if choice == "0":
                print("Tạm biệt!")
                break

            # 1. Xe đến trạm
            elif choice == "1":
                bien_so = input("Nhập biển số xe: ")
                pin = input("Nhập mức pin hiện tại (%): ")

                ket_qua = tram.xe_den(bien_so, pin)

                loai, bien_so_chuan = ket_qua

                if loai == "uu_tien":
                    print(f"Xe {bien_so_chuan} được thêm vào hàng ưu tiên.")
                else:
                    print(f"Xe {bien_so_chuan} được thêm vào hàng thường.")

            # 2. Gọi xe vào trụ sạc
            elif choice == "2":
                bien_so = tram.goi_xe()

                if bien_so is None:
                    print("Không có xe trong hàng chờ.")
                else:
                    print(f"Xe {bien_so} được gọi vào trụ sạc.")

            # 3. Xe rời hàng chờ
            elif choice == "3":
                bien_so = input("Nhập biển số xe cần rời hàng: ")

                ket_qua = tram.roi_hang(bien_so)

                if ket_qua:
                    print(f"Xe {chuan_hoa_bien_so(bien_so)} đã rời hàng chờ.")
                else:
                    print("Không tìm thấy xe trong hàng chờ.")

            # 4. Xem hàng chờ
            elif choice == "4":
                print("Hàng chờ ưu tiên:")
                print(noi(tram.hang_uu_tien))

                print("Hàng chờ thường:")
                print(noi(tram.hang_thuong))

            # 5. Đặt lịch sạc
            elif choice == "5":
                bien_so = input("Nhập biển số xe cần đặt lịch: ")

                lich.dat_lich(bien_so)

                print(f"Đã đặt lịch sạc cho xe {bien_so}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            # 6. Huỷ lịch sạc
            elif choice == "6":
                bien_so = input("Nhập biển số xe cần huỷ lịch: ")

                lich.huy_lich(bien_so)

                print(f"Đã huỷ lịch sạc của xe {bien_so}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            # 7. Hoàn tác lịch
            elif choice == "7":
                ket_qua = lich.hoan_tac()

                if ket_qua is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của xe {ket_qua}.")

                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            # 8. Làm lại lịch
            elif choice == "8":
                ket_qua = lich.lam_lai()

                if ket_qua is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của xe {ket_qua}.")

                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            # 9. Tính tiền sạc
            elif choice == "9":
                kwh = float(input("Nhập số điện tiêu thụ (kWh): "))

                if kwh < 0:
                    raise ValueError("Số kWh không được âm")

                tong_tien = tien_sac(kwh)

                print(f"Tiền sạc: {dinh_dang_tien(tong_tien)}")

            # 10. Đo hiệu năng hàng đợi
            elif choice == "10":
                cac_n = [20000, 40000, 80000]

                ket_qua = do_goi_het(cac_n)

                for n, ms_list, ms_linked, ms_deque in ket_qua:
                    print(f"Số phần tử: {n}")
                    print(f"List: {ms_list:.3f} ms")
                    print(f"LinkedQueue: {ms_linked:.3f} ms")
                    print(f"Deque: {ms_deque:.3f} ms")
                    print("-" * 40)

            # Lựa chọn không hợp lệ
            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 0 đến 10."
                )

        except ValueError as e:
            print(f"Lỗi: {e}")

        except IndexError as e:
            print(f"Lỗi: {e}")

        except Exception as e:
            print(f"Lỗi: {e}")

        print()


if __name__ == "__main__":
    main()
