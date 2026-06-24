class InventoryItem:
    def __init__(self, id, name, category, quantity, unit_price, storage_fee):
        self.id = id 
        self.name = name 
        self.category = category 
        self.quantity = quantity 
        self.unit_price = unit_price 
        self.storage_fee = storage_fee
        self.total_inventory_value = 0.0
        self.inventory_type = ""
        self.calculate_inventory_value()
        self.classify_inventory()

    def calculate_inventory_value(self):
        self.total_inventory_value = self.quantity * self.unit_price + self.storage_fee
    def classify_inventory(self):
        if self.total_inventory_value >= 50000000:
            self.inventory_type ="Rất cao"
        elif self.total_inventory_value >= 20000000:
            self.inventory_type = "Cao"
        elif self.total_inventory_value >= 5000000:
            self.inventory_type = "Trung bình"
        elif self.total_inventory_value < 5000000:
            self.inventory_type = "Thấp"
    
class InventoryManager:
    def __init__(self):
        self.items = []
    
    def add_item(self):
        while True:
            id = input("Nhập mã hàng hóa: ").strip().upper()
            if not id:
                print("Mã hàng không được để trống. Vui lòng nhập lại!")
                continue
            flag = 0
            for item in self.items:
                if item.id == id:
                    flag = 1
                    print("Mã hàng đã tồn tại!")
                    break
            if flag == 1:
                continue
            break
        while True:
            name = input("Nhập tên hàng hóa: ").strip()
            if not name:
                print("Tên hàng hóa không được để trống. Vui lòng nhập lại!")
                continue
            break
        while True:
            category = input("Nhập Doanh mục hàng hóa: ").strip()
            if not category:
                print("Doanh mục hàng hóa không được để trống. Vui lòng nhập lại!")
                continue
            break

        while True:
            try:
                quantity = input("Nhập số lượng tồn kho: ")
                quantity = int(quantity)
                if quantity < 0 or quantity > 100000:
                    print("Số lượng tồn kho phải là số nguyên từ 0 đến 100,000")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ")
        
        while True:
            try:
                unit_price = input("Nhập đơn giá: ")
                unit_price = float(unit_price)
                if unit_price < 0:
                    print("Đơn giá phải lớn hơn hoặc bằng 0")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ")
        while True:
            try:
                storage_fee = input("Nhập chi phí lưu kho: ")
                storage_fee = float(storage_fee)
                if storage_fee < 0:
                    print("Chi phí lưu kho phải lớn hơn hoặc bằng 0")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ")
        
        new_inventory = InventoryItem(id, name, category, quantity, unit_price, storage_fee)
        self.items.append(new_inventory)
        print("Đã thêm hàng thành công")
        
        
            
    def show_all(self):
        if not self.items:
            print("Danh sách hàng hóa đang rỗng!")
            return
        print("--------- Danh sách hàng hóa ---------")
        print(f"{"Mã hàng hóa":<11} | {"Tên hàng hóa":<20} | {"Danh mục":<15} | {"Số lượng tồn kho":<16} | {"Đơn giá nhập":<12} | {"Chi phí lưu kho":<16} | {"Tổng giá trị tồn kho":<20} | {"Phân loại tồn kho":<20}")
        for item in self.items:
            print(f"{item.id:<11} | {item.name:<20} | {item.category:<15} | {item.quantity:<16} | {item.unit_price:<12} | {item.storage_fee:<16} | {item.total_inventory_value:<20} | {item.inventory_type:<20}") 
    def update_item(self):
        if not self.items:
            print("Danh sách hàng hóa đang rỗng!")
            return
        while True:
            id = input("Nhập mã hàng hóa cần cập nhật: ").strip().upper()
            if not id:
                print("Mã hàng không được để trống. Vui lòng nhập lại!")
                continue
            break
        for item in self.items:
            if item.id == id:
                print("Đã tìm thấy mã cần cập nhật!")
                while True:
                    try:
                        quantity = input("Nhập số lượng tồn kho: ")
                        quantity = int(quantity)
                        if quantity < 0 or quantity > 100000:
                            print("Số lượng tồn kho phải là số nguyên từ 0 đến 100,000")
                            continue
                        break
                    except ValueError:
                        print("Dữ liệu không hợp lệ")
                item.quantity = quantity
                
                while True:
                    try:
                        unit_price = input("Nhập đơn giá: ")
                        unit_price = float(unit_price)
                        if unit_price < 0:
                            print("Đơn giá phải lớn hơn hoặc bằng 0")
                            continue
                        break
                    except ValueError:
                        print("Dữ liệu không hợp lệ")
                item.unit_price = unit_price
                while True:
                    try:
                        storage_fee = input("Nhập chi phí lưu kho: ")
                        storage_fee = float(storage_fee)
                        if storage_fee < 0:
                            print("Chi phí lưu kho phải lớn hơn hoặc bằng 0")
                            continue
                        break
                    except ValueError:
                        print("Dữ liệu không hợp lệ")
                item.storage_fee = storage_fee
                item.calculate_inventory_value()
                item.classify_inventory()
                print("Cập nhật hàng hóa thành công")
                return
        print("Không tìm thấy hàng hóa cần cập nhật!")

            
    def delete_item(self):
        if not self.items:
            print("Danh sách hàng hóa đang rỗng!")
            return
        while True:
            id = input("Nhập mã hàng hóa cần xóa: ").strip().upper()
            if not id:
                print("Mã hàng không được để trống. Vui lòng nhập lại!")
                continue
            break
        for item in self.items:
            if item.id == id:
                while True:
                    choice_delete = input("Bạn có chắc muốn xóa đơn hàng này không? (Y/N): ").upper()
                    if choice_delete == 'Y':
                        self.items.remove(item)
                        print("Đã xóa thành công!")
                        return
                    elif choice_delete == 'N':
                        print("Hủy thao tác xóa!")
                        return
                    else:
                        print("Vui lòng chọn Y/N ")
        print("Không tìm thấy hàng hóa cần xóa!")
        
    def search_item(self):
        if not self.items:
            print("Danh sách hàng hóa đang rỗng!")
            return
        while True:
            search_category_name = input("Nhập Doanh mục hàng hóa hoặc tên hàng hóa bạn cần tìm: ").strip().upper()
            if not search_category_name:
                print("Doanh mục hàng hóa không được để trống. Vui lòng nhập lại!")
                continue
            break
        search_list = []
        for item in self.items:
            if search_category_name in item.category.upper() or search_category_name in item.name.upper():
                search_list.append(item)
        
        if not search_list:
            print("Không tìm thấy hàng hóa phù hợp!")
            return
        print("--------- Danh sách hàng hóa đang tìm kiếm ---------")
        print(f"{"Mã hàng hóa":<11} | {"Tên hàng hóa":<20} | {"Danh mục":<15} | {"Số lượng tồn kho":<16} | {"Đơn giá nhập":<12} | {"Chi phí lưu kho":<16} | {"Tổng giá trị tồn kho":<20} | {"Phân loại tồn kho":<20}")
        for item in search_list:
            print(f"{item.id:<11} | {item.name:<20} | {item.category:<15} | {item.quantity:<16} | {item.unit_price:<12} | {item.storage_fee:<16} | {item.total_inventory_value:<20} | {item.inventory_type:<20}") 

def display_menu():
    print("""
=========================== Menu ============================
1. Hiển thị danh sách hàng hóa
2. Thêm hàng hóa mới
3. Cập nhật hàng hóa
4. Xóa hàng hóa
5. Tìm kiếm hàng hóa
6. Thoát
=============================================================""")

def main():
    manager = InventoryManager()
    while True:
        display_menu()
        choice = input("Nhập lựa chọn của bạn (1-6): ")
        match choice:
            case '1':
                manager.show_all()
            case '2':
                manager.add_item()
            case '3':
                manager.update_item()
            case '4':
                manager.delete_item()
            case '5':
                manager.search_item()
            case '6':
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý kho hàng!")
                break
            case _:
                print("Vui lòng nhập lại!")

main()