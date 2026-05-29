product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 15},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 10}
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn (1-5): ")

    if choice == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for i in range(len(product_list)):
                p = product_list[i]
                print(f"{i+1}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Số lượng: {p['quantity']}")

    elif choice == "2":
        pid = input("Nhập mã sản phẩm: ").strip().upper()
        is_exist = False
        for p in product_list:
            if p["product_id"] == pid:
                is_exist = True
        
        if is_exist:
            print("Mã sản phẩm bị trùng")
        else:
            name = input("Nhập tên sản phẩm: ")
            price_str = input("Nhập giá sản phẩm: ")
            qty_str = input("Nhập số lượng sản phẩm: ")
            
            if price_str.isdigit() and qty_str.isdigit() and int(price_str) > 0 and int(qty_str) > 0:
                new_product = {"product_id": pid, "product_name": name, "price": int(price_str), "quantity": int(qty_str)}
                product_list.append(new_product)
                print("Thêm sản phẩm thành công")
            else:
                print("Giá/số lượng không hợp lệ")

    elif choice == "3":
        pid = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        found = False
        for p in product_list:
            if p["product_id"] == pid:
                p["product_name"] = input("Nhập tên mới: ")
                p["price"] = int(input("Nhập giá mới: "))
                p["quantity"] = int(input("Nhập số lượng mới: "))
                found = True
                print("Cập nhật thành công")
                break
        if not found:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")

    elif choice == "4":
        pid = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        found = False
        for i in range(len(product_list)):
            if product_list[i]["product_id"] == pid:
                del product_list[i]
                found = True
                print("Xóa thành công")
                break
        if not found:
            print("Không tìm thấy mã sản phẩm cần xóa!")

    elif choice == "5":
        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")