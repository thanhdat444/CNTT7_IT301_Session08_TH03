"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    customers = make_list()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                print("1. Toàn bộ  2. Một trang 3 khách")
                choose = input("Chọn cách xem: ").strip()
                match choose:
                    case "1":
                        print(customers.to_text())
                        print(f"Tổng: {customers.count()} khách")
                    case "2":
                        start = input("Từ vị trí: ")

                        try:
                            result = page(customers, start)

                            for position, value in result:
                                print(f"{position}. {value}")

                        except ValueError as e:
                            print(f"Lỗi: {e}")
                    case _:
                        print("Lỗi: Lựa chọn không hợp lệ!!")
            case "2":
                customer_input = input("Mã khách: ")

                try:
                    code, position = deposit(customers, customer_input)
                    print(f"Đã nhận cọc của {code}, vị trí số {position}")
                except ValueError as e:
                    print(f"Lỗi: {e}")
                
            case "3":
                customer_input = input("Mã khách: ")
                position_text = input("Nhập vị trí muốn chèn: ").strip()

                try:
                    code, position = prioritize(customers, customer_input, position_text)
                    print(f"Đã chèn {code} vào vị trí {position}.")
                except ValueError as e:
                    print(f"Lỗi: {e}")

            case "4":
                position_text = input("Vị trí cần hủy: ")

                try:
                    code, position = cancel_at(customers, position_text)
                    print(f"Đã hủy {code} vị trí {position}.")
                except ValueError as e:
                    print(f"Lỗi: {e}")
                    
            case "5":
                print("Cảm ơn đã dùng chương trình!!")
                break
            case _:
                print("Lỗi: Lựa chọn không hợp lệ!!")


if __name__ == "__main__":
    main()
