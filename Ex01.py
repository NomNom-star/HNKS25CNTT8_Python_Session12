cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]

while True:
    print("\n===== SHOPEE CART MANAGEMENT SYSTEM =====")
    print("1. Xem chi tiết giỏ hàng và Tổng tiền")
    print("2. Thêm sản phẩm mới hoặc Tăng số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        print("\n--- CHI TIẾT GIỎ HÀNG ---")

        print("-" * 100)
        print(f"{'STT':<5} | {'Mã SP':<10} | {'Tên Sản Phẩm':<25} | {'SL':<8} | {'Đơn Giá':<15} | {'Thành Tiền':<20} |")
        print("-" * 100)

        total_quantity = 0
        total_money = 0

        for i in range(len(cart_items)):
            item = cart_items[i]
            total_price = item["number"] * item["price"]

            print(
                f"{i+1:<5} | "
                f"{item['id']:<10} | "
                f"{item['name']:<25} | "
                f"{item['number']:<8} | "
                f"{item['price']:<15} | "
                f"{total_price:<20} |"
            )

            total_quantity += item["number"]
            total_money += total_price

        print("-" * 100)
        print("Tổng số lượng sản phẩm:", total_quantity)
        print("Tổng tiền thanh toán:", format(total_money, ","), "VNĐ")

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm: ")
        product_name = input("Nhập tên sản phẩm: ")

        quantity = input("Nhập số lượng: ")
        price = input("Nhập đơn giá: ")

        if not quantity.isdigit() or not price.isdigit():
            print("Vui lòng nhập số!")
            continue

        quantity = int(quantity)
        price = int(price)

        if quantity <= 0 or price < 0:
            print("Dữ liệu không hợp lệ!")
            continue

        found = False

        for item in cart_items:
            if item["id"] == product_id:
                item["number"] += quantity
                found = True
                print("Đã cộng dồn số lượng!")
                break

        if not found:
            cart_items.append({
                "id": product_id,
                "name": product_name,
                "number": quantity,
                "price": price
            })
            print("Thêm sản phẩm thành công!")

    elif choice == "3":
        product_id = input("Nhập mã sản phẩm: ")

        new_quantity = input("Nhập số lượng mới: ")

        if not new_quantity.isdigit():
            print("Vui lòng nhập số!")
            continue

        new_quantity = int(new_quantity)

        if new_quantity <= 0:
            print("Số lượng không hợp lệ!")
            continue

        found = False

        for item in cart_items:
            if item["id"] == product_id:
                item["number"] = new_quantity
                found = True
                print("Cập nhật thành công!")
                break

        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "4":
        product_id = input("Nhập mã sản phẩm cần xóa: ")

        found = False

        for item in cart_items:
            if item["id"] == product_id:
                cart_items.remove(item)
                found = True
                print("Xóa sản phẩm thành công!")
                break

        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 5.")