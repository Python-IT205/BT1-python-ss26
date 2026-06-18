# **3. Tên lỗi (Exception) khi chạy đến dòng `if w1 > w2:` và nguyên nhân:**
# * **Tên lỗi:** `TypeError`
# * **Nguyên nhân:** Mặc định trong Python, toán tử lớn hơn (`>`) không biết cách so sánh hai đối tượng phức tạp tự định nghĩa (Custom Objects) từ một Class trừ khi lập trình viên định nghĩa rõ tiêu chí so sánh cho nó thông qua Magic Method.

# **4. Dunder method cần khai báo và số lượng tham số:**
# * **Dunder method cần dùng:** `__gt__(self, other)` (viết tắt của *Greater Than*).
# * **Số lượng tham số:** Nhận vào **2 tham số** (bao gồm chính đối tượng đó `self` và đối tượng được dùng để so sánh cùng `other`).

# ---

# ## (2) Sửa Lỗi (Refactoring)

# Dưới đây là đoạn code chuẩn chỉnh đã được khắc phục toàn bộ các lỗi trên bằng cách áp dụng chính xác `super()` và kỹ thuật Kế thừa kết hợp Nạp chồng toán tử (Operator Overloading):

# ```python
# # Lớp cha: Nhân vật cơ bản
# class Character:
#     def __init__(self, name, hp, attack_power):
#         self.name = name
#         self.hp = hp
#         self.attack_power = attack_power

# # Lớp con: Chiến binh cận chiến
# class Warrior(Character):
#     def __init__(self, name, hp, attack_power, bonus_armor):
#         # Sửa lỗi 1: Triệu hồi hàm khởi tạo của lớp cha để kế thừa thuộc tính
#         super().__init__(name, hp, attack_power)
#         self.bonus_armor = bonus_armor

#     def get_total_power(self):
#         return self.attack_power + self.bonus_armor

#     # Sửa lỗi 2: Nạp chồng toán tử '>' để so sánh tổng sức mạnh chiến đấu
#     def __gt__(self, other):
#         if not isinstance(other, Warrior):
#             return NotImplemented
#         return self.get_total_power() > other.get_total_power()

# # --- KỊCH BẢN MATCHMAKING ĐÃ SỬA LỖI ---
# # Tạo 2 đối tượng chiến binh
# w1 = Warrior("Arthur", 1000, 150, 50)  # Sức mạnh tổng: 150 + 50 = 200
# w2 = Warrior("Lancelot", 900, 180, 10) # Sức mạnh tổng: 180 + 10 = 190

# # In thông báo xuất trận
# print(f"Chiến binh {w1.name} xuất trận!")

# # So sánh sức mạnh bằng toán tử > nhờ vào hàm __gt__
# if w1 > w2:
#     print(f"{w1.name} mạnh hơn {w2.name}!")
# else:
#     print(f"{w2.name} mạnh hơn hoặc hòa!")
    