order_list = ["GE001", "GE002", "GE003"]

while True:
    print("\n===== Hệ thống quản lý đơn hàng của Grab Express =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    menu_choice = input("Nhập lựa chọn của bạn: ").strip()

    if menu_choice == "1":
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("\nDanh sách đơn hàng hiện tại:")
            for index in range(len(order_list)):
                print(f"{index + 1}. {order_list[index]}")
    elif menu_choice == "2":

        new_order = input("Nhập mã đơn hàng mới: ")
        new_order = new_order.strip().upper()
        order_list.append(new_order)

        print("Thêm đơn hàng thành công!")
        print("Danh sách hiện tại:", order_list)
    elif menu_choice == "3":

        delete_order = input("Nhập mã đơn hàng cần xóa: ")
        delete_order = delete_order.strip().upper()

        if delete_order in order_list:
            order_list.remove(delete_order)
            print("Xóa đơn hàng thành công!")
            print("Danh sách hiện tại:", order_list)
        else:
            print("Không tìm thấy mã đơn hàng cần xóa!")
    elif menu_choice == "4":

        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")