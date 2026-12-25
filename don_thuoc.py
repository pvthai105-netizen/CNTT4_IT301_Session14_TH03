"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book



def parse_items(text):
    """Phân tích danh sách thuốc và kiểm tra dữ liệu."""
    result = []
    seen = set()

    list_str = text.split(",")

    for item in list_str:
        item = item.strip()

        # Tách mã thuốc và số lượng, chấp nhận x hoặc X
        parts = item.lower().rsplit(" x", 1)

        if len(parts) != 2:
            raise ValueError(f"Dòng thuốc sai dạng: {item}")

        medicine = parts[0].strip().upper()
        quantity_text = parts[1].strip()

        if not (2 <= len(medicine) <= 8 and medicine.isalnum()):
            raise ValueError(f"Dòng thuốc sai dạng: {item}")

        if not quantity_text.isdigit():
            raise ValueError(f"Dòng thuốc sai dạng: {item}")

        quantity = int(quantity_text)

        if quantity < 1 or quantity > 10:
            raise ValueError(f"Dòng thuốc sai dạng: {item}")

        if medicine in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {medicine}")

        seen.add(medicine)
        result.append((medicine, quantity))

    return result





def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    # Chuẩn hóa số điện thoại, bỏ toàn bộ khoảng trắng
    phone = "".join(phone_text.split())
    if len(phone) != 10 or not phone.isdigit() or phone[0] != "0":
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    items = parse_items(items_text)
    order_id = "DT" + str(book["next"]).zfill(4)
    book["orders"][order_id] = {
        "phone": phone,
        "items": items
    }
    book["by_phone"].setdefault(phone, []).append(order_id)
    book["next"] += 1

    return order_id



def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    # Chuẩn hóa số điện thoại, bỏ khoảng trắng
    phone = "".join(phone_text.split())
    # Tìm danh sách đơn của khách
    order_list = book["by_phone"].get(phone, [])
    # Nếu khách chưa có đơn
    if len(order_list) == 0:
        raise ValueError(f"Khách {phone} chưa có đơn")
    return order_list

def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    # Lấy danh sách đơn của khách
    order_list = orders_of(book, phone_text)
    # Dict lưu tổng số lượng từng thuốc
    medicine_count = {}
    # Duyệt từng đơn
    for order_id in order_list:
        order = book["orders"][order_id]
        # Duyệt từng thuốc trong đơn
        for medicine, quantity in order["items"]:
            # Nếu thuốc chưa có thì khởi tạo bằng 0
            medicine_count.setdefault(medicine, 0)
            # Cộng số lượng thuốc
            medicine_count[medicine] += quantity
    # Tìm thuốc có số lượng lớn nhất
    best_medicine = None
    best_quantity = 0
    for medicine, quantity in medicine_count.items():
        if quantity > best_quantity:
            best_medicine = medicine
            best_quantity = quantity

    return (best_medicine, best_quantity)


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    # Chuẩn hóa mã đơn
    order_id = order_text.strip().upper()
    # Kiểm tra đơn có tồn tại không
    if order_id not in book["orders"]:
        raise ValueError(f"Không có đơn {order_id}")
    # Lấy số điện thoại của khách
    phone = book["orders"][order_id]["phone"]
    # Xóa đơn khỏi dict orders
    del book["orders"][order_id]
    # Xóa mã đơn khỏi danh sách của khách
    book["by_phone"][phone].remove(order_id)

    return phone