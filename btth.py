class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price        
        self.is_available = True      
        
    @property
    def price(self):
        return self.__price
        
    def toggle_available(self):
        self.is_available = not self.is_available

def find_drink_by_code(code, menu_list):
    for drink in menu_list:
        if drink.code.upper() == code.upper():
            return drink
    return None

def main():
    menu = [
        Drink("CF01", "Cà phê sữa", 35000),
        Drink("TS01", "Trà sữa matcha", 45000),
        Drink("TD01", "Trà đào cam sả", 40000)
    ]

    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
        print("1. Xem danh sách đồ uống")
        print("2. Thêm đồ uống mới")
        print("3. Cập nhật trạng thái kinh doanh")
        print("4. Thoát chương trình")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        match choice:
            case '1':
                print("\n--- DANH SÁCH ĐỒ UỐNG ---")
                print(f"{'Mã món':<8} | {'Tên món':<20} | {'Giá bán':<8} | {'Trạng thái'}")
                print("-" * 55)
                
                for drink in menu:
                    status_text = "Đang bán" if drink.is_available else "Ngừng bán"
                    print(f"{drink.code:<8} | {drink.name:<20} | {drink.price:<8} | {status_text}")
                    
            case '2':
                print("\n--- THÊM ĐỒ UỐNG MỚI ---")
                code = input("Nhập mã món: ").strip().upper()
                
                if find_drink_by_code(code, menu):
                    print("Mã món đã tồn tại trong hệ thống!")
                    continue
                    
                name = input("Nhập tên món: ").strip()
                
                try:
                    price = int(input("Nhập giá bán: ").strip())
                    if price <= 0:
                        print("Giá bán không hợp lệ!")
                        continue
                except ValueError:
                    print("Lỗi: Giá bán phải là một số nguyên!")
                    continue
                    
                new_drink = Drink(code, name, price)
                menu.append(new_drink)
                print(f"\nThành công: Đã thêm món {name} vào thực đơn!")
                
            case '3':
                print("\n--- CẬP NHẬT TRẠNG THÁI ---")
                code = input("Nhập mã món cần cập nhật: ").strip().upper()
                
                drink = find_drink_by_code(code, menu)
                if drink:
                    drink.toggle_available()
                    
                    new_status = "Đang bán" if drink.is_available else "Ngừng bán"
                    print(f"\nĐã cập nhật trạng thái món {drink.code}")
                    print(f"Trạng thái hiện tại: {new_status}")
                else:
                    print("\nKhông tìm thấy món có mã này!")
                    
            case '4':
                print("\nCảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
                break
                
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 4.")

if __name__ == "__main__":
    main()