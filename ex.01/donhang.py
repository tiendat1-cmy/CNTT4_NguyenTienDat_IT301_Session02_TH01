SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"

"""Thông tin đơn hàng"""
def format_order(order):
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Logic đếm tổng đơn và tính tổng tiền thu hộ."""
    return len(orders), sum(order[3] for order in orders)


def find_order(orders, code):
    """Tìm kiếm tuyến tính """
    clean_code = code.strip().upper()
    comparisons = 0

    for order in orders:
        comparisons += 1
        if order[0].strip().upper() == clean_code:
            return order, comparisons

    return None, comparisons


def add_order(orders, code, name, district, cod_text):
    """kiểm tra dữ liệu validate"""
    clean_code = code.strip().upper()
    clean_name = name.strip()
    clean_district = district.strip()
    clean_cod = str(cod_text).strip()

    if not clean_code:
        raise ValueError("Mã đơn không được để trống")

    for order in orders:
        if order[0].strip().upper() == clean_code:
            raise ValueError(f"Mã đơn {clean_code} đã tồn tại")

    if not clean_name:
        raise ValueError("Người nhận không được để trống")

    if not clean_district:
        raise ValueError("Quận không được để trống")

    if not clean_cod.isdigit():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    new_order = [clean_code, clean_name, clean_district, int(clean_cod)]
    orders.append(new_order)
    return new_order


def count_by_district(orders, district):
    """Logic chuẩn hóa tên quận và đếm số đơn khớp."""
    clean_district = district.strip().lower()
    return sum(1 for order in orders if order[2].strip().lower() == clean_district)