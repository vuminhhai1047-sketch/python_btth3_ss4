total_invoice = int(input('Nhập số lượng hóa đơn trong ca: '))


first_money = int(input('Nhập giá trị hóa đơn thứ 1: '))

max_money = first_money
min_money = first_money


for i in range(2, total_invoice + 1):
    total_money = int(input(f'Nhập giá trị hóa đơn thứ {i}: '))

    if total_money > max_money:
        max_money = total_money

    if total_money < min_money:
        min_money = total_money

print('---KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE---')
print(f'Hóa đơn có giá trị cao nhất: {max_money}')
print(f'Hóa đơn có giá trị nhỏ nhất: {min_money}')