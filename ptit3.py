def input_price():
    while True:
        try:
            price = float(input("Nhập giá: "))
        except ValueError:
            print("Giá không hợp lệ")
        else:
            if price >= 0:
                return price
            print("Giá không được âm")


def input_stock():
    while True:
        try:
            stock = int(input("Nhập số lượng: "))
        except ValueError:
            print("Dữ liệu phải là số")
        else:
            if stock >= 0:
                return stock
            print("Số lượng không được âm")


def find_product(products, product_id):
    for product in products:
        if product["id"] == product_id:
            return product
    return None


def add_product(products):
    products.append({"id": input("Nhập mã SP: "),"name": input("Nhập tên SP: "),
        "price": input_price(),"stock": input_stock()
    })


def import_stock(products):
    product = find_product(products, input("Nhập mã SP: "))

    if not product:
        print("Không tìm thấy sản phẩm")
        return

    product["stock"] += input_stock()
    print("Nhập hàng thành công")


def export_stock(products):
    product = find_product(products, input("Nhập mã SP: "))

    if not product:
        print("Không tìm thấy sản phẩm")
        return

    quantity = input_stock()

    if quantity > product["stock"]:
        print("Xuất quá số lượng tồn kho")
        return

    product["stock"] -= quantity
    print("Xuất hàng thành công")


def display_products(products):
    if not products:
        print("Kho trống")
        return

    for product in products:
        print(f"{product['id']} - {product['name']} - {product['price']} - {product['stock']}")


def calculate_inventory_value(products):
    print(sum(product["price"] * product["stock"] for product in products))


def sort_products(products):
    products.sort(key=lambda product: product["price"])
    print("Đã sắp xếp")


def search_product(products):
    product = find_product(products, input("Nhập mã SP: "))
    print(product if product else "Không tìm thấy sản phẩm")


def show_menu():
    print("""
===== INVENTORY MANAGEMENT =====
1. Nhập sản phẩm
2. Nhập hàng
3. Xuất hàng
4. Tìm sản phẩm
5. Xem tồn kho
6. Tổng giá trị kho
7. Sắp xếp theo giá
0. Thoát
""")


def main():
    products = []

    while True:
        show_menu()

        choice = input("Chọn chức năng: ")
        match choice:
            case "1":
                add_product(products)
            case "2":
                import_stock(products)
            case "3":
                export_stock(products)
            case "4":
                search_product(products)
            case "5":
                display_products(products)
            case "6":
                calculate_inventory_value(products)
            case "7":
                sort_products(products)
            case "0":
                break
            case _:
                print("Lựa chọn không hợp lệ")


main()