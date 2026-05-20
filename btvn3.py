total=0
count=int(input('Nhập số lượng hoá đơn trong ca:'))
max=-999999
min=99999999
for i in range(1,count+1):
    money=int(input(f'Nhập giá trị hoá đơn thứ {i}:'))
    total+=money
    if(money>max):
        max=money
    if(money<min):
        min=money
    
print('Kết quả tính toán')
print(f'Hoá đơn có giá trị cao nhất {max}')
print(f'Hoá đơn có giá trị nhỏ nhất {min}')
