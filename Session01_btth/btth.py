import random;
# nhập
user_name = str(input("Nhập tên bệnh nhân: "))
gender = str(input("Nhập giới tính: "))
year_of_birth = int(input("Nhập năm sinh: "))
number_phone = str(input("Nhập số điện thoại: "))
email = str(input("Nhập email: "))
symptom = str(input("Nhập triệu chứng ban đầu: "))
expense = float(input("Nhập chi phí khám: "))
# mã bệnh nhân
random_number = random.randint(100, 999)
patient_id = "BN" + str(year_of_birth) + str(random_number)
# in
print("--- Thẻ bệnh nhân---")
print("Mã bệnh nhân:", patient_id)
print("Tên:", user_name, type(user_name))
print("Giới tính:", gender, type(gender))
print("Năm sinh:", year_of_birth, type(year_of_birth))
print("Điện thoại:", number_phone, type(number_phone))
print("Email:", email, type(email))
print("Triệu chứng:", symptom, type(symptom))
print("chi phí", expense, type(expense))
