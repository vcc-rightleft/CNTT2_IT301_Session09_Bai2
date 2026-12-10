"""Giao diện dòng lệnh hàng chờ Viettel Post."""
from hang_cho import make_line, take_ticket, call_next, position, leave


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL POST - HÀNG CHỜ NHẬN HÀNG =====")
    print("1. Xem hàng chờ")
    print("2. Lấy số")
    print("3. Gọi khách tiếp theo")
    print("4. Tra vị trí")
    print("5. Khách bỏ về")
    print("6. Thoát")


def main():
    line = make_line()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
            if choice == "1":
                print(line.to_text())
                print(f"Đang chờ: {line.count()} khách")
            elif choice == "2":
                ahead = line.count()
                code = take_ticket(line)
                print(f"Đã cấp số {code}. Phía trước có {ahead} khách.")
            elif choice == "3":
                try:
                    code = call_next(line)
                    print(f"Mời khách số {code} đến quầy.")
                except IndexError:
                    print("Không còn khách trong hàng chờ.")
            elif choice == "4":
                text = input("Số thứ tự: ")
                pos = position(line, text)
                print(f"{text.strip().upper()} đang ở vị trí {pos}, còn {pos - 1} khách phía trước.")
            elif choice == "5":
                code = leave(line, input("Số thứ tự: "))
                print(f"Khách số {code} đã rời hàng chờ.")
            elif choice == "6":
                print("Bưu cục đóng cửa. Hẹn gặp lại!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nBưu cục đóng cửa. Hẹn gặp lại!")
            break


if __name__ == "__main__":
    main()
