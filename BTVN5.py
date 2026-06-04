# Dữ liệu ban đầu
product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20, "sold": 5, "returned": 1, "discount": 0},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 8, "sold": 3, "returned": 0, "discount": 10},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 3, "sold": 7, "returned": 1, "discount": 15}
]

def get_status(qty):
    if qty == 0: return "Hết hàng"
    if qty <= 5: return "Sắp hết hàng"
    return "Còn hàng"

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm\n2. Bán sản phẩm\n3. Xử lý đổi trả\n4. Áp dụng giảm giá\n5. Nhập thêm hàng\n6. Thoát")
    choice = input("Lựa chọn của bạn: ")

    if choice == '1':
        for p in product_list:
            print(f"Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Tồn kho: {p['quantity']} | Đã bán: {p['sold']} | Đổi trả: {p['returned']} | Giảm giá: {p['discount']}% | Trạng thái: {get_status(p['quantity'])}")

    elif choice == '2': # Bán hàng
        pid = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        p = next((x for x in product_list if x['product_id'] == pid), None)
        if not p: print("Không tìm thấy sản phẩm cần bán")
        else:
            try:
                qty = int(input("Nhập số lượng khách mua: "))
                if qty <= 0: raise ValueError
                if qty > p['quantity']: print("Số lượng trong kho không đủ để bán")
                else:
                    p['quantity'] -= qty
                    p['sold'] += qty
                    total = (p['price'] * (100 - p['discount']) / 100) * qty
                    print(f"Thanh toán thành công! Tổng tiền: {int(total)}")
            except ValueError: print("Số lượng mua không hợp lệ")

    elif choice == '3': # Đổi trả
        pid = input("Nhập mã sản phẩm khách muốn đổi/trả: ").strip().upper()
        p = next((x for x in product_list if x['product_id'] == pid), None)
        if not p: print("Không tìm thấy sản phẩm cần đổi trả")
        else:
            try:
                qty = int(input("Nhập số lượng đổi/trả: "))
                if qty <= 0: raise ValueError
                if qty > p['sold']: print("Số lượng đổi/trả không được vượt quá số lượng đã bán")
                else:
                    p['sold'] -= qty
                    p['quantity'] += qty
                    p['returned'] += qty
                    print("Xử lý đổi trả thành công!")
            except ValueError: print("Số lượng đổi/trả không hợp lệ")

    elif choice == '4': # Giảm giá
        pid = input("Nhập mã sản phẩm cần áp dụng giảm giá: ").strip().upper()
        p = next((x for x in product_list if x['product_id'] == pid), None)
        if not p: print("Không tìm thấy sản phẩm")
        else:
            try:
                d = int(input("Nhập % giảm giá (0-70): "))
                if 0 <= d <= 70: p['discount'] = d
                else: raise ValueError
            except ValueError: print("Phần trăm giảm giá không hợp lệ")

    elif choice == '5': # Nhập hàng
        pid = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        p = next((x for x in product_list if x['product_id'] == pid), None)
        if not p: print("Không tìm thấy sản phẩm")
        else:
            try:
                qty = int(input("Nhập số lượng nhập thêm: "))
                if qty <= 0: raise ValueError
                p['quantity'] += qty
            except ValueError: print("Số lượng không hợp lệ")

    elif choice == '6':
        print("Thoát chương trình."); break
    else:
        print("\"Lựa chọn không hợp lệ\", vui lòng nhập lại!")