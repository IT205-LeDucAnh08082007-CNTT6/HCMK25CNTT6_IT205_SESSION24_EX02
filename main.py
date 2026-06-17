class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.points = points  

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if not isinstance(value, int) or value < 0:
            print("Dữ liệu điểm không hợp lệ!")
            if not hasattr(self, '_MemberCard__points'):
                self.__points = 0
        else:
            self.__points = value

    def add_points(self, amount):
        self.points += amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000

card1 = MemberCard("Le Van C", 100)

print("--- THỬ THAO TÁC SAI ---")
card1.points = -50
print(f"Điểm sau khi gán lỗi: {card1.points}\n") 

print("--- GỌI STATIC METHOD ĐỘC LẬP TỪ CLASS ---")

result = MemberCard.is_eligible_for_voucher(250000)
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")