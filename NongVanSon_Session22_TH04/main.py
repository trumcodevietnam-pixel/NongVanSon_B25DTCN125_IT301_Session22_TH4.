"""Chương trình menu dòng lệnh tính cước taxi Vinasun. Chạy: python main.py"""
from cuoc_taxi import LIMITS, RATES, NAMES, money, show_km, check_car, parse_km, tier_of, fare, many_trips


def show_menu(car):
    """Có sẵn. In menu chính kèm loại xe đang chọn."""
    print()
    print("===== VINASUN - TÍNH CƯỚC (%s) =====" % NAMES[car].upper())
    print("1. Xem bảng cước")
    print("2. Chọn loại xe")
    print("3. Tính cước một chuyến")
    print("4. Tính cước nhiều chuyến")
    print("5. Thoát")


def show_table(car):
    """Có sẵn. In bảng cước của loại xe car."""
    lows = [0] + LIMITS
    for k, rate in enumerate(RATES[car]):
        to = "đến " + show_km(LIMITS[k]) if k < len(LIMITS) else "trên " + show_km(lows[k])
        print("Bậc %d (%s): %s/km" % (k + 1, to, money(rate)))


def main():
    """Vòng lặp menu; bắt đầu với xe 4 chỗ; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    car = "4"
    while True:
        show_menu(car)
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_table(car)
            elif choice == "2":
                print("4. Xe 4 chỗ")
                print("7. Xe 7 chỗ")
                car = check_car(input("Chọn loại xe (4/7): "))
                print(f"Đang tính cho xe {car} chỗ")
            elif choice == "3":
                tenths = parse_km(input("Quãng đường (km): "))
                print(f"{show_km(tenths)} | bậc {tier_of(tenths) + 1} | {money(fare(car, tenths))}")
            elif choice == "4":
                # Kiểm tra toàn bộ trước khi in bất kỳ chuyến nào.
                rows = many_trips(car, input("Nhập các chuyến (cách nhau bằng dấu ;): "))
                for tenths, tier, cost in rows:
                    print(f"{show_km(tenths)} | bậc {tier + 1} | {money(cost)}")
                print(f"Tổng {len(rows)} chuyến: {money(sum(row[2] for row in rows))}")
            elif choice == "5":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            break


if __name__ == "__main__":
    main()
