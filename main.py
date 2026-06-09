available_seats = 50
flight_revenue = 0.0

MAX_SEATS = 50
BASE_PRICE = 2000.0


def calculate_ticket_cost(ticket_quantity, ticket_class):
    """
    Tính tổng chi phí đặt vé máy bay.

    Parameters:
        ticket_quantity (int): Số lượng vé khách hàng muốn mua.
        ticket_class (int): Hạng vé, 1 là Economy, 2 là Business.

    Returns:
        float: Tổng tiền cuối cùng sau khi cộng 5% phí dịch vụ.
    """
    if ticket_class == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5

    subtotal = ticket_price * ticket_quantity
    service_fee = subtotal * 0.05
    total_payment = subtotal + service_fee

    return total_payment


def book_tickets(ticket_quantity, total_payment):
    """
    Xử lý đặt vé và cập nhật ghế trống, doanh thu.

    Parameters:
        ticket_quantity (int): Số lượng vé muốn đặt.
        total_payment (float): Tổng tiền thanh toán.

    Returns:
        bool: True nếu đặt vé thành công, False nếu không đủ ghế.
    """
    global available_seats, flight_revenue

    if ticket_quantity > available_seats:
        return False

    available_seats -= ticket_quantity
    flight_revenue += total_payment
    return True


def refund_tickets(ticket_quantity):
    """
    Xử lý hủy vé và hoàn tiền.

    Parameters:
        ticket_quantity (int): Số lượng vé muốn hủy.

    Returns:
        float: Số tiền được hoàn. Trả về -1 nếu số lượng hủy không hợp lệ.
    """
    global available_seats, flight_revenue

    if available_seats + ticket_quantity > MAX_SEATS:
        return -1

    refund_amount = BASE_PRICE * 0.8 * ticket_quantity

    available_seats += ticket_quantity
    flight_revenue -= refund_amount

    return refund_amount


def display_flight_status():
    """
    In báo cáo tình trạng chuyến bay theo định dạng:
    - Mã chuyến bay
    - Sức chứa tối đa
    - Số ghế đã đặt
    - Số ghế còn trống
    - Tổng doanh thu hiện tại

    Parameters:
        None

    Returns:
        None
    """
    booked_seats = MAX_SEATS - available_seats

    print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")


def get_ticket_class_name(ticket_class):
    """
    Chuyển mã hạng vé thành tên hạng vé.

    Parameters:
        ticket_class (int): Mã hạng vé, 1 là Economy, 2 là Business.

    Returns:
        str: Tên hạng vé tương ứng.
    """
    if ticket_class == 1:
        return "Economy"
    return "Business"


def main():
    """
    Chạy menu chính của hệ thống đặt vé máy bay.

    Parameters:
        None

    Returns:
        None
    """
    while True:
        print("""
============= SKYBOOKING SYSTEM =============
Chuyến bay: VN2026 | Khởi hành: Hà Nội
1. Đặt vé máy bay
2. Hủy vé & Hoàn tiền
3. Xem tình trạng chuyến bay
4. Đóng hệ thống
=============================================
""")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            print("--- ĐẶT VÉ MÁY BAY ---")
            ticket_quantity = int(input("Nhập số lượng vé: "))

            if ticket_quantity <= 0:
                print("Số lượng vé không hợp lệ.")
                continue

            if ticket_quantity > available_seats:
                print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
                continue

            ticket_class = int(input("Chọn hạng vé (1: Economy, 2: Business): "))

            if ticket_class != 1 and ticket_class != 2:
                print("Hạng vé không hợp lệ.")
                continue

            total_payment = calculate_ticket_cost(ticket_quantity, ticket_class)

            if ticket_class == 1:
                ticket_price = BASE_PRICE
            else:
                ticket_price = BASE_PRICE * 1.5

            subtotal = ticket_price * ticket_quantity
            service_fee = subtotal * 0.05
            class_name = get_ticket_class_name(ticket_class)

            if book_tickets(ticket_quantity, total_payment):
                print("-> Xác nhận đặt chỗ:")
                print(f"Số lượng: {ticket_quantity} | Hạng: {class_name}")
                print(f"Tạm tính: ${subtotal}")
                print(f"Phí dịch vụ (5%): ${service_fee}")
                print(f"Tổng thanh toán: ${total_payment}")
                print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")
            else:
                print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")

        elif choice == "2":
            print("--- HỦY VÉ & HOÀN TIỀN ---")
            ticket_quantity = int(input("Nhập số lượng vé muốn hủy: "))

            if ticket_quantity <= 0:
                print("Số lượng vé không hợp lệ.")
                continue

            refund_amount = refund_tickets(ticket_quantity)

            if refund_amount == -1:
                print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
            else:
                print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_amount} (80% giá cơ bản).")
                print(f"Ghế trống hiện tại: {available_seats}")

        elif choice == "3":
            display_flight_status()

        elif choice == "4":
            print("Hệ thống đã đóng. Kết thúc phiên làm việc.")
            break

        else:
            print("Lựa chọn không hợp lệ.")


main()