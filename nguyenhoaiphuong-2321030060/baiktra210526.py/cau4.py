a = int(input("Nhập số nguyên dương a: "))
b = int(input("Nhập số nguyên dương b: "))
tong = a + b
print("Tổng của a và b là:", tong)
chu_so_lon_nhat = 0
for chu in str(tong):
    if int(chu) > chu_so_lon_nhat:
        chu_so_lon_nhat = int(chu)
print("Chữ số lớn nhất trong tổng là:", chu_so_lon_nhat)
