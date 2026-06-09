Product_infor = [
    {
        'id': 'SP001',
        'name': 'chuot khong day Logitech',
        'capital_price': 250000,
        'stock': 15,
        'safety_stock': 20,
        'total_in_stock': 3750000,
        'status': 'Cảnh báo'
    }
]
def display(product_list):
    print('\n================ DANH SÁCH SẢN PHẨM ================')
    if not product_list:
        print("Kho hàng hiện tại trống!")
        return
    print(f"{'ID':<7} | {'Tên sản phẩm':<25} | {'Giá vốn':<10} | {'Tồn kho':<8} | {'Trạng thái':<12}")
    for item in product_list:
        print(f"{item['id']:<7} | {item['name']:<25} | {item['capital_price']:<10,} | {item['stock']:<8} | {item['status']:<12}")

def addProduct(Product_infor):
    print('\n--- KHAI BÁO SẢN PHẨM MỚI ---')
    p_id = input("Nhập ID sản phẩm (ví dụ: SP002): ").strip()
    if p_id == '':
         print('vui lòng không để trống')
    else:    
        duplicate = False
        for item in Product_infor:
            if item['id'] == p_id:
                    duplicate = True
                    print("Lỗi: ID sản phẩm đã tồn tại!")
                    break
            else:
                name = input("Nhập tên sản phẩm: ")
                capital_price = int(input("Nhập giá vốn: "))
                stock = int(input("Nhập số lượng tồn kho hiện tại: "))
                safety_stock = int(input("Nhập mức tồn kho an toàn: "))
                
                total_in_stock = capital_price * stock
                status = 'An toàn' if stock >= safety_stock else 'Cảnh báo'
                
                new_product = {
                    'id': p_id,
                    'name': name,
                    'capital_price': capital_price,
                    'stock': stock,
                    'safety_stock': safety_stock,
                    'total_in_stock': total_in_stock,
                    'status': status
                }
                Product_infor.append(new_product)
                print("Thêm sản phẩm mới thành công!")

def updateProduct(Product_infor):
    print('\n--- CẬP NHẬT SẢN PHẨM ---')
    p_id = input("Nhập ID sản phẩm cần cập nhật: ")
    found = False
    for item in Product_infor:
            if item['id'] == p_id:
                new_stock = int(input(f"Nhập số lượng mới (Hiện tại {item['stock']}): "))
                new_price = int(input(f"Nhập giá vốn mới (Hiện tại {item['capital_price']}): "))
                
                item['stock'] = new_stock
                item['capital_price'] = new_price
                item['total_in_stock'] = new_stock * new_price
                item['status'] = 'An toàn' if new_stock > item['safety_stock']  else 'Cảnh báo'
                
                print("Cập nhật thông tin thành công!")
                found = True
                break
    if not found:
            print("Không tìm thấy sản phẩm có ID này.")

def deleteProduct(Product_infor):
    print('\n--- XÓA SẢN PHẨM ---')
    p_id = input("Nhập ID sản phẩm cần xóa: ")
    found = False
    for item in Product_infor:
            if item['id'] == p_id:
                Product_infor.remove(item)
                print(f"Đã xóa sản phẩm {p_id} thành công!")
                found = True
                break
    if not found:
            print("Không tìm thấy sản phẩm để xóa.")
     
def findProduct():
    print('\n--- TÌM KIẾM SẢN PHẨM ---')
    keyword = input("Nhập ID hoặc Tên sản phẩm cần tìm: ").lower()
    results = []
    for item in Product_infor:
        if keyword in item['id'].lower() or keyword in item['name'].lower():
            results.append(item)   
    display(results)

def statisticalProduct(Product_infor):
    print('\n--- THỐNG KÊ KHO HÀNG ---')
    total_items = len(Product_infor)
    total_value = sum(item['total_in_stock'] for item in Product_infor)
    warning_count = sum(1 for item in Product_infor if item['status'] in ['Cảnh báo', 'cảnh báo'])
    safe_count = total_items - warning_count    
    print(f"Tổng số dòng sản phẩm: {total_items}")
    print(f"Tổng giá trị phần cứng trong kho: {total_value:,} VND")
    print(f"Số sản phẩm ở trạng thái An toàn: {safe_count}")
    print(f"Số sản phẩm ở trạng thái Cảnh báo (Dưới mức an toàn): {warning_count}")
    print('----------------------------------------\n')                
while True:
    print('___________ Quản Lý Đơn Hàng ___________')
    print('1. Hiển thị danh sách kho hàng          ')
    print('2. Khai báo sản phẩm mới                ')
    print('3. Cập nhật số lượng và giá vốn         ')
    print('4. Xóa sản phẩm khỏi danh mục           ')
    print('5. Tìm kiếm sản phẩm (theo id hoặc tên) ')
    print('6. Thống kê trạng thái kho hàng         ')
    print('7. Phân loại trạng thái tự động         ')
    print('8. Thoát chương trình                   ')
    print('________________________________________')
    choice = input('Nhập lựa chọn của bạn (1-8): ')

    if choice == '1':
        display(Product_infor)
    elif choice == '2':
        addProduct(Product_infor)
    elif choice == '3':
        updateProduct(Product_infor)
    elif choice == '4':
        deleteProduct(Product_infor)
    elif choice == '5':
        findProduct()
    elif choice == '6':
        statisticalProduct(Product_infor)
    elif choice == '7':
        print('em không làm được ạ')  
    elif choice == '8':
        print('cảm ơn bạn đã sử dụng chương trình')
        break
    else:
        print('lựa chọn không hợp lệ , vui lòng nhập đúng !')   