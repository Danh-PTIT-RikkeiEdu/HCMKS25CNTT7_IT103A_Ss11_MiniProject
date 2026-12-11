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
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    tram = TramSac()
    lich = LichSac()
    print(MENU)

    while True:
        try:
            lua_chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:
            print("Tạm biệt!\n")
            break

        try:
            match lua_chon:
                case "0":
                    print("Tạm biệt!")
                    print()
                    break

                case "1":
                    bs_text = input("Biển số: ")
                    pin_text = input("Phần trăm pin: ")
                    loai, bs = tram.xe_den(bs_text, pin_text)
                    if loai == "uu_tien":
                        print(f"Đã xếp {bs} vào hàng ưu tiên.")
                    else:
                        print(f"Đã xếp {bs} vào hàng thường.")

                case "2":
                    bs = tram.goi_xe()
                    if bs is None:
                        print("Không có xe đang chờ.")
                    else:
                        print(f"Mời xe {bs} vào trụ sạc.")

                case "3":
                    bs = chuan_hoa_bien_so(input("Biển số: "))
                    if tram.roi_hang(bs):
                        print(f"Xe {bs} đã rời hàng chờ.")
                    else:
                        print("Lỗi: Không tìm thấy xe trong hàng chờ")

                case "4":
                    uu_tien = tram.hang_uu_tien.to_list()
                    thuong = tram.hang_thuong.to_list()
                    print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")
                    print(f"Thường ({len(thuong)}): {noi(thuong)}")
                    print(f"Vừa gọi: {noi(list(tram.gan_day))}")

                case "5":
                    bs = chuan_hoa_bien_so(input("Biển số: "))
                    lich.dat_lich(bs)
                    print(f"Đã đặt lịch cho {bs}.")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")

                case "6":
                    bs = chuan_hoa_bien_so(input("Biển số: "))
                    if lich.huy_lich(bs):
                        print(f"Đã huỷ lịch của {bs}.")
                    else:
                        print("Lỗi: Không có lịch của xe này")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")

                case "7":
                    bs = lich.hoan_tac()
                    if bs is None:
                        print("Không có thao tác để hoàn tác.")
                    else:
                        print(f"Đã hoàn tác thao tác của {bs}.")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")

                case "8":
                    bs = lich.lam_lai()
                    if bs is None:
                        print("Không có thao tác để làm lại.")
                    else:
                        print(f"Đã làm lại thao tác của {bs}.")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")

                case "9":
                    kwh_text = input("Số kWh: ").strip()
                    try:
                        kwh = int(kwh_text)
                    except ValueError:
                        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                    if not 1 <= kwh <= 200:
                        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                    print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")

                case "10":
                    ket_qua = do_goi_het([20000, 40000, 80000])
                    print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                    for n, ms_list, ms_linked, ms_deque in ket_qua:
                        print(f"{n} | {ms_list:.1f} | {ms_linked:.1f} | {ms_deque:.1f}")

                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")

        except ValueError as loi:
            print(f"Lỗi: {loi}")

        print()


if __name__ == "__main__":
    main()