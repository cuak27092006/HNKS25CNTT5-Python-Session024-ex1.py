# # 1 lỗi
# Đổi tên thuộc tính:
# → __total_amount
# Chỉ cho đọc:
# → @property
# Lỗi ở self.vat_rate = new_rate:
# → Tạo biến instance mới, không đổi biến class → lệch dữ liệu.
# # 2 Sửa lỗi
class CoffeeOrder:
    # Class Attribute (dùng chung toàn hệ thống)
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0  # Đóng gói dữ liệu

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    @property
    def total_amount(self):
        return self.__total_amount

    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate

order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

order_table1.add_item(50000)
order_table2.add_item(30000)

try:
    order_table1.__total_amount = 0
except:
    print("Không thể truy cập trực tiếp!")

print("Bàn 1:", order_table1.total_amount)  # vẫn 50000

CoffeeOrder.update_vat_rate(0.08)

print("VAT bàn 1:", order_table1.vat_rate)
print("VAT bàn 2:", order_table2.vat_rate)
print("Bàn 1 sau VAT:", order_table1.calculate_final_bill())
print("Bàn 2 sau VAT:", order_table2.calculate_final_bill())