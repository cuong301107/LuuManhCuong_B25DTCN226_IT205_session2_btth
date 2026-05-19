# em tìm hiểu exit từ trước r thầy đừng đánh em AI nha :<<

name = input('nhập tên bệnh nhân:')
if name =='': 
    print('tên không được để trống')
    exit()
    
year_of_birth = int(input('nhập năm sinh: '))
if  year_of_birth < 1900 or year_of_birth > 2026:
    print('bạn này du hành thời gian à??')
    exit()
    
sick_days = int(input('nhập số ngày bệnh: '))
temperature = float(input('nhập nhiệt độ: '))
if temperature <30 or temperature > 45:
    print('nhập không hợp lệ hoặc cho bệnh nhân vào nhà xác đi ạ !!')
    exit()
    
examination_fee = int(input('nhập phí khám:'))
if examination_fee < 0 :
    print('ủa chẳng lẽ khám cũng phải cho tiền hã ba ?')
    exit()

# calulator
years_old = int(2026 - year_of_birth)
surcharge =int(examination_fee * 0.1)
total_bill = int(examination_fee + surcharge)

status = 'i don`t know'
if temperature > 38 and sick_days > 3 : 
    status=('Nguy hiểm')
elif temperature > 38:
    status=('sốt cao')
elif temperature > 37.5:
    status=('sốt nhẹ')
else:
    status=('ổn lòi lìa')

nested_if = 'i don`t know'
if status =='Nguy hiểm':
    if years_old > 60:
        nested_if = "cấp cứu"
    else:
        nested_if = "ưu tiên cao"
else:
    nested_if = 'bình thường'
    
cost_level = 'i don`t know'
if total_bill > 500000:
    cost_level ='cao'
else:
    cost_level ='thấp'

# render 
print("---------- KẾT QUẢ BỆNH NHÂN ----------")
print(f"Tên bệnh nhân: {name}")
print(f"Năm sinh: {year_of_birth}")
print(f"Tuổi: {years_old}")
print(f"Số ngày bệnh: {sick_days}")
print(f"Nhiệt độ: {temperature}\n")
print(f"Tình trạng: {status}")
print(f"Mức ưu tiên: {nested_if}\n")
print(f"Phí khám: {examination_fee}")
print(f"Phụ thu: {surcharge}")
print(f"Tổng hóa đơn: {total_bill}")
print(f"Mức chi phí: {cost_level}")
print('------------------------------------')
