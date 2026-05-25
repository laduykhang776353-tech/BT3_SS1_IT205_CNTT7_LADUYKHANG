# Hệ thống tiếp nhận bệnh án
# Dữ liệu nhập vào
# - Họ và tên bệnh nhân
# - Mã bệnh án  (BN + năm sinh + 3 số random)
# - Khoa/Phòng khám chỉ định (VD: Khoa nội, Phòng mắt,...)

# Hiển thị dữ liệu nhập vào thông qua Phiếu khám bệnh điện tử

# #
# Bắt đầu chương trình

# Nhập tên bệnh nhân
# Lưu vào biến name_patient

# Nhập mã bệnh án
# Lưu vào biến id_patient

# Nhập phòng khám chỉ định
# Lưu vào biến department

# Hiển thị tiêu đề phiếu khám

# Hiển thị tên bệnh nhân
# Hiển thị mã bệnh án
# Hiển thị phòng khám chỉ định

# Kết thúc chương trình
# Khai báo và input()
name_patient = input('Nhập tên bệnh nhân: ')
id_patient = input('Mã bệnh án: ')
department = input('Nhập phòng khám chỉ định: ')


print ('===============================')
print ('--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---')
print ('===============================')

print ('Bệnh nhân :', name_patient)
print ('Mã BA     :', id_patient)
print ('Chuyển tới:', department)

print ('===============================')
print ('Tiếp nhận bệnh nhân thành công.')