# kiểu dữ kiệu tuple:
# giống list nhưng bộ giá trị của nó là hằng số ko thay đổi
# dùng để bảo vệ dữ liệu nhanh hơn list,
# định nghĩa trong dấu ngoặc đơn(),phân tách bởi dấu phẩy,có thể bị trùng lặp

'''
if __name__ == '__main__':
    print('luân')
    name_room = ('luan','khanh','nam','2 anh','việt ')
    print(name_room)
    print(name_room[0:2])
    # giá trị phần tử cua tuple ko thay đổi
    # sử dụng trong vòn lặp
for i in name_room:
    print(i)
    # cộng 2 tuple --> nối 2 tuple vào với nhau
    # nhân 2 tuple --> sẽ tạo ra 2 bản như nhau
    # tìm xem có bên trong hay ko
print('hoàng' in name_room)
    # sử dụng hàm len --> độ dài
x = len(name_room)
print(x)
    # đếm số lần xuất hiện (count)
print(name_room.count('luan'))
#tìm min,max,sum
print(max(name_room))# theo chữ cái
print(sum(name_room))# chỉ cộng đc số
# sắp xếp và chuyển về list
list = sorted(name_room) # sắp xếp thứ tự
print(list)
'''

# kiểu dữ liệu dictionnary(từ điển),
# lưu trữ cặp giá trị,key:value,
# sắp xếp theo thứ tự có thể thay đổi,ko trùng lặp về phần key,
# có thể thay đổi,thêm bớt,..

'''
if __name__ == '__main__':
    print('luan')


sinhvien = {
    "họ và tên": "luân",
    'mã lớp': 'k59sn',
    'điểm toán': '7'
}
print(sinhvien['họ và tên'])
print(sinhvien)

# sử dụng get để lấy giá trị
print(sinhvien.get('mã lớp'))
# thay đổi giá trị cập nhật

sinhvien['mã lớp'] = 'k59sn1'
print(sinhvien)
sinhvien.update({'mã lớp':'k59sn2','điểm toán': '6'})
print(sinhvien)

# thêm các mục khác ---> giống như cái trên nhưng key phải khác với các key trên
# xóa bỏ các mục pop(),popitem(),del
sinhvien.pop('họ và tên')
print(sinhvien)
sinhvien.popitem()# mục cuối cùng
print(sinhvien)
del sinhvien['mã lớp']# lưu ý nếu bỏ ngoặc vuông đi thì nó sẽ xóa hết
print(sinhvien)
# clear --> xóa hết bên trong sinhvien.clear()

# phần quan trọng hay sử dụng:
sinhvien = {
    "họ và tên": "luân",
    'mã lớp': 'k59sn',
    'điểm toán': '7'
}
for x in sinhvien.keys():
    print(x)
for y in sinhvien.values():
    print(y)
for x,y in sinhvien.items():
    print(x,y)
'''
# kiểu dữ liệu set:
'''
# list:danh sách,có thể thay đổi ,chỉnh sửa ,trùng lặp
# tuple:ko chỉnh sửa thêm bớt ko trùng lặp
# set: tập hợp ,ko có thứ tự ,ko trùng nhau về giá trị,ko thể thay đổi ,có quyền thêm hoặc xóa ,độc lập riêng biệt ,ko trùng lặp ,
# cách sử dụng:{}


monhoc = {'toan','li','hoa'}
print(monhoc)
# duyệt các phần tử
for x in monhoc:
    print(x)
# thêm phần tử
monhoc.add('tieng anh')
print(monhoc)
hocthem = {'kinh te hoc','ppnckh'}
monhoc.update(hocthem)
print(monhoc)
# thêm list vào set
luan = ['tập gym','chơi']
monhoc.update(luan)
#xóa phần tử
monhoc.remove('li') # nếu phần tử tiếng anh ko co trong set sẽ báo lỗi
monhoc.discard('tieng anh') # nếu phần tử tiếng anh ko co trong set sẽ ko báo lỗi nó sẽ bỏ qua
monhoc.pop() # xóa phần tử đầu tiên
del monhoc
print(monhoc)
'''

# ôn lại vòng lặp while trong python
# lặp đi lặp lại nhiều lần và khi nào điều kiện còn đúng thì vòng lặp while còn thực thi,
# còn nếu sai thì ngừng vòn lặp
'''
if __name__ == '__main__':
    print('helo python')
while True:
    n = int(input('nhập số nguyên dương: '))
    if n<0:
        print('nhập lại')
    else:
        break # thoát khỏi vòng lặp while

# kiến thức hay: vòng lặp for or while đều có thể có else,
# phần else được thực thi nếu điều kiện vòng lặp while được đánh giá là False
# khác với break nhé xem ví dụ dưới đây sẽ hiểu

j = 0
while(j<=10):
    print(j,'bên trong vòng lặp')
    j+=1
else:
    print(j,'bên ngoài vòng lặp')
'''
'''
if __name__ == '__main__':
    print('luân')
# bài tập vòng lặp chuyển đổi từ số thập phân sang số nhị phân
while True:
    n = int(input('nhập số nguyên dương n: '))
    if n<0:
        print('nhập lại')
    else:
        break
ketqua = ""
while(n>0):
    ketqua =str(n%2)+ketqua
    n//=2
else:
    print('hệ nhị phân: ',ketqua)
'''
'''
if __name__ == '__main__':
    print('hi pycharm')
# CÂU LỆNH BREAK VÀ CONTINUE
# BREAK: kết thúc vòng lặp chứa nó,
# Nếu nằm trong vòng lặp lồng nhau thì nó sẽ kết thúc vòng lặp trong cùng,
# VD:

for i in range(0,10):
    print(i)
    if(i>5):
        break
n=100
while n>0:
    print(n)
    n//=2
    if n<50:
        break

for i in range(2,10):
    for j in range(1,11):
        print('{0}x{1}={2}'.format(i,j,i*j))
        if j>5:
            break
    print("\n") # i chạy hết một lượt xong rồi ngăn cách rồi mới quay lại 


# CONTINUE:
# Bỏ qua phần còn lại bên trong vòng lặp của lần lặp hiện tại,
# Vòng lặp không kết thúc nhưng tiếp tục với lần lặp tiếp theo,
# Bản chất continue: bỏ qua phần còn lại khi nó gặp điều kiện đúng và nó tiếp tục thực hiện lần lặp tiếp theo,
# Bản chất break: Ngưng luôn vòng lặp khi thỏa mãn điều kiện nào đó
# Xem ví dụ dưới đây sẽ hiểu:
for i in range(0,10):
    if(i%2==1):
        continue
    print(i) # in ra số chẵn    
'''

# BÀI TẬP RÚT THĂM TRÚNG THƯỞNG:
# 1. thêm một số điện thoại dự thưởng vào thùng
# 2. xóa một số điện thoại dự thưởng ra khỏi thùng
# 3. quay số ngẫu nhiên lấy ra một số điện thoại trúng thưởng
# cách dử dụng import random Câu lệnh này sẽ nhập module random vào chương trình của bạn.
# Sau khi thực hiện câu lệnh này, bạn có thể sử dụng các hàm và thuộc tính trong module random.
# Một số hàm và thuộc tính thường được sử dụng trong module random bao gồm:
# Hàm random() trả về một số thực ngẫu nhiên trong khoảng từ 0 đến 1.
# Hàm randint(a, b) trả về một số nguyên ngẫu nhiên trong khoảng từ a đến b.
# Hàm randrange(a, b[, step]) trả về một số nguyên ngẫu nhiên trong khoảng từ a đến b, với bước nhảy là step.
# Hàm choice(seq) trả về một phần tử ngẫu nhiên trong chuỗi seq.(cách này cũng khá hay nhé)
# Hàm shuffle(seq) xáo trộn các phần tử trong chuỗi seq.
'''
import random
sđt_dt = set()
def SĐT_duthuong(sđt_dt):
    n = int(input('Nhập số,số điện thoại dự thưởng bạn muốn thêm: '))
    for i in range(n):
        print('Nhập số điện thoại thứ '+str(i+1)+ ':')
        sđt = int(input('SĐT: '))
        sđt_dt.add(sđt)
    return sđt_dt
def xoa_duthuong():
    n = int(input('Nhập số điện thoại dự thưởng bạn muốn xóa: '))
    sđt_dt.discard(n)
    return sđt_dt
def quay_duthuong():
    snn=random.randint(0,len(sđt_dt))
    i = 0
    for x in sđt_dt:
        if(i==snn):
            break
        i=i+1
    print('Chúc mừng sđt: '+str(x)+' đã trúng thưởng!')
    sđt_dt.discard(x)
if __name__ == '__main__':
    while True:
        print('<<<<<<VÒNG QUAY ĐẶC BIỆT>>>>>>')
        print('1.Thêm số điện thoại dự thưởng')
        print('2.Xóa số điện thoại dự thưởng')
        print('3.Vòng quay may mắn ')
        n = int(input('Nhập lựa chọn: '))
        if n == 1:
            SĐT_duthuong(sđt_dt)
            print('Danh sách số điện thoại dự thưởng: ',sđt_dt)
        elif n == 2:
            xoa_duthuong()
            print('Danh sách số điện thoại dự thưởng sau khi xóa: ',sđt_dt)
        elif n == 3:
            quay_duthuong()
            print('Danh sách số điện thoại dự thưởng còn lại: ',sđt_dt)
        else:
            print('Cảm ơn bạn đã tham chương trình')
            break
'''

# Bài Tập:
# xây dựng một từ điển,có các chức năng như sau(người dùng lựa chọn chức năng thông qua menu):
# 1. Thêm một từ vựng mới (kèm nghĩa của từ vựng) vào từ điển.
# 2. Tra cứu ý nghĩa của một từ vựng.
# 3. Cập nhật ý nghĩa cho một từ vựng.
# 4. Cho phép người dùng xóa đi một từ vựng trong từ điển.
# 5. Cho phép người dùng xóa đi toàn bộ từ vựng.
# 6. Cho phép người dùng in ra toàn bộ từ vựng
# 7. Cho phép người dùng in ra toàn bộ tù điển theo cấu trúc: 'từ vựng' : 'ý nghĩa'
# 8. Kết thúc chương trình.
'''
tu_dien = {}
def themtu():
    while True:
        tienganh = input("Nhập từ tiếng Anh (q để thoát): ")
        if tienganh == "q":
            break
        tiengviet = input("Nhập nghĩa tiếng Việt: ")
        tu_dien[tienganh] = tiengviet
    return
def tracuu():
    tienganh = input('nhap tu vung ban muon tra: ')
    print('y nghia: ',tu_dien[tienganh])
    return
def xoatuvung():
    tienganh = input('nhap tu vung can xoa: ')
    tu_dien.pop(tienganh)
    return
def intoanbo():
    print('Danh sach cac tu vung trong tu dien!')
    for x,y in tu_dien.items():
        print(x, ':' ,y)
    return

if __name__ == '__main__':
    print('luan')
    while True:
        print('>>>>>>>TỪ ĐIỂN<<<<<<<<')
        print("""
                 1. Thêm một từ vựng mới (kèm nghĩa của từ vựng) vào từ điển.
                 2. Tra cứu ý nghĩa của một từ vựng.
                 3. Cập nhật ý nghĩa cho một từ vựng.
                 4. Cho phép người dùng xóa đi một từ vựng trong từ điển.
                 5. Cho phép người dùng in ra toàn bộ tù điển theo cấu trúc: 'từ vựng' : 'ý nghĩa'.
                 6. Kết thúc chương trình.
                 """)
        stt = int(input('nhập lựa chọn vui long nhập số : '))
        if (stt == 1 or stt == 3):
            themtu()
        elif (stt == 2):
            tracuu()
        elif (stt == 4):
            xoatuvung()
        elif (stt == 5):
            intoanbo()
        elif (stt == 6):
            break
        else:
            print('nhập lựa chọn không đúng!')
'''

'''
# BÀI 1:
a = input('nhập vào một chuỗi bất kỳ: ')
# a. tổng số ký tự trong chuỗi:
print(len(a))
# b. repeated 10 time
for i in range(10):
   print(a,end='  ')
# c. kí tự đầu tiên của chuỗi
print('kí từ đầu tiên: ',a[0])
# d. 3 kí tự đầu tiên của chuỗi
print('3 kí tự đầu tiên của chuỗi: ',a[:3])
# e. 3 kí tự cuối cùng của chuỗi
print('ba kí tự cuối cùng của chuỗi: ',a[-3:])
# f. chuỗi ngược
print('chuỗi ngược: ',a[ : : -1])
# g. không rõ câu hỏi
# h. xóa kí tự cuối và đầu
print('xóa kí tự cuối, đầu: ',a[1:-1])
# viết hoa
print('chuối viết hoa: ',a.upper())
# thay a - e
print('thay chữ a-e: ',a.replace('a','e'))
# mỗi chữ cái được thay thế bằng một khoảng trắng
a = a.lower()
for c in 'abcdefghijklmnopqrstuvwxyz':
   a = a.replace(c,' ')
print('chữ đã được xử lí: ',a)
'''
'''
# BÀI 2:
nhap_chuoi = input('nhập một chuỗi bất kì: ')
a = 0
for c in 'abcdefghijklmnopqrstuvwxyz':
   for i in nhap_chuoi:
      if c==i:
         a+=1
print('số từ trong chuỗi là: ',a)
'''
'''
# BÀI 3:
def check_parentheses(formula):
    opening_coount = 0
    closing_count = 0
    for char in formula:
        if char == '(':
            opening_coount+=1
        elif char == ')':
            closing_count+=1
            if closing_count > opening_coount:
                return False
    return opening_coount == closing_count
formala = input('enter a formula: ')
if check_parentheses(formala):
    print('The formula has balanced parentheses')
else:
    print('The formula has unbalanced parentheses')
'''
'''
# BÀI 7:
def palindrome(words):
    clean_word = ''.join(char.lower() for char in words if char.isalnum())
    return clean_word == clean_word[ : : -1]
words = input('enter a word: ')
if palindrome(words):
    print('this is a palindrome')
else:
    print('this is not a palindrome')
'''
"""
def thuat_toan(list):
    n = len(list)
    for i in range(0,n):
        for j in range(0,i+1):
            if list[j] < list[i]:
                list[i],list[j] = list[j],list[i]
    return list
"""
def min_of_list(list2):
    min_number = 0
    n = len(list)
    for i in range(0,n):
        for j in range(0,i+1):
            if list[i]<list[j]:
                min_number = list[i]
    return min_number
def thuat_toan(list1):
    n = len(list)
    for i in range(0,n):
        a = min(list[i:])
        list[i] = a
    return list
if __name__ == "__main__":
    print("hi, python")
    list = [8, 10, 5, 15, 11, 25, 6, 9, 3]
    min_of_list(list)
    print(list)













































































































































