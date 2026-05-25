# input : full_name(str) , medical_code(str) , department(str)
# output : Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/Phòng khám]

full_name = input('Nhập họ tên bệnh nhân: ')
medical_code = input('Nhập mã bệnh án: ')
department = input('Nhập khoa/Phòng khám: ')

print('Bệnh nhân: ' + full_name + ' - Mã BA: ' + medical_code + ' - Chuyển tới: ' + department) 
print(f'Bệnh nhân {full_name} - Mã BA: {medical_code} - Chuyển tới: {department}') 


