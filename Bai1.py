#(1) Phan tich loi
# luồng thực thi của chương trình : chương trình sẽ dừng tạm thời cho người dùng nhập dữ liệu trước rồi mới chạy print để in dữ liệu ra màn hình
# chương trình không bị crash nhưng dữ liệu bị in sai vì các tên biến đang bị gắn sai vị trí của nhau nên khiến cho dữ liệu bị in sai nhưng cú pháp và logic vẫn đúng
# Nguyên nhân gây lỗi: do gán sai vị trí của biến ở mỗi phần print nên mới xảy ra việc sai lệch dữ liệu
# sửa code 
print(' --- HỆ THỐNG TIEP NHẬN BỆNH NHÂN --- ');
name_patient = input ('Nhập tên bệnh nhân: ');
age = int(input('Mời bạn nhập tuổi: '));
symptom = input('Mời bạn nhập triệu chứng bênh: ');
print(' -- PHIẾU KHÁM BỆNH --- ');
print ('Tên bệnh nhân:', name_patient);
print('Tuổi:', age);
print ('Triệu chứng:', symptom);