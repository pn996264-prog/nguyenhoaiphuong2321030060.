a = int(input("Nhập a: "))
b = int(input("Nhập b: "))

min_digit = 9
temp = b

while temp > 0:
    digit = temp % 10
    if digit < min_digit:
        min_digit = digit
    temp //= 10

if min_digit != 0 and a % min_digit == 0:
    print(a, "chia hết cho chữ số nhỏ nhất của", b)
else:
    print(a, "không chia hết cho chữ số nhỏ nhất của", b)