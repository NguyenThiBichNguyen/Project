# GIAO DIỆN BÁO CÁO.///

print("\t"*2+"-"*57)
print("\t"*2+"|"+"\t"+"*"*42+"\t"+"|") 
print("\t"*2+"|"+"\t"+"*"*6,end="Chuong Trinh Hoc Thong Minh*******"+"\t"+"|"+"\n")
print("\t"*2+"|"+"\t"+"*"*42+"\t"+"|")
print("\t"*2+"-"*57)
print()
print("\t"+"-"*72)
print("\t"+"|"+"="*33, end="MENU"+"="*33+"|"+"\n")
print("\t"+"-"*72)
print("\t"+"_"*72)
# Xem lịch

def dayofmonth(nhap_thang,nhap_nam):
    if nhap_thang in [1,3,5,7,8,10,12]:
            return("có 31 ngày")
    elif nhap_thang in [4,6,9,11]:
            return("có 30 ngày")
    if nhap_thang==2:
        if nhap_nam%400==0 or nhap_nam%4==0 and nhap_nam%100!=0:
            return("có 29 ngày")
        else:
            return("có 28 ngày")
        
# Tính lương
def tinh_luong(so_gio,luong):
        luong_co_đinh=0
        if so_gio> 40:
            luong_co_đinh=luong*40
            time_tang_ca=so_gio-40
            luong_tang_ca=time_tang_ca*luong*1.5
            return luong_co_đinh+luong_tang_ca
        else:
            return so_gio*luong
        
# Xem danh sách lương
def danh_sach_luong(so_luong):
    danh_sach=[]
    for i in range (1,so_luong+1):
        luong_nhan_vien=float(input(f"Nhập lương nhân viên thứ {i}: "))
        danh_sach.append(luong_nhan_vien)
    return danh_sach
def sap_xep_luong(danh_sach):
    sap_xep= sorted(danh_sach,reverse= False)
    return sap_xep

# Xem thông tin
def thong_tin_nhanvien(nhap_ten):
    du_lieu=nhap_ten.split()
    ten_lot=""
    ten=du_lieu[-1]
    for i in range (len(du_lieu)-1):
        ten_lot=du_lieu[i]+" "
    return ten_lot, ten, nhap_ten

# Tính điểm trung bình
def diem_trung_binh():
    so_mon=int(input("Nhập số môn học để tính điểm trung bình << không nhập bằng chữ >>: "))
    tong_he_so=0
    diem_he_so=0
    for i in range(1,so_mon+1):
        print(f"----MÔN HỌC THỨ {i}----")
        while True: 
            diem_so=float(input("=> Vui lòng nhập số điểm của bạn [0.0 -> 10.0]: "))
            if 0.0<= diem_so<=10.0:
                break
        while True:
            nhap_he_so=float(input("=> Nhập hệ số của bạn (khuyến khích nhập: 1, 1.5, 2, 2.5, hoặc 3): "))   
            if nhap_he_so in [1, 1.5, 2, 2.5, 3]:
                break
        tong_he_so=tong_he_so+ nhap_he_so
        diem_he_so=diem_he_so+(diem_so*nhap_he_so)
    diem_tb= diem_he_so/tong_he_so
    return so_mon, tong_he_so, diem_tb

# Hỏi người dùng
def hoi_tiep_tuc():
    while  True:
        tiep_tuc=input("Bạn có muốn tiếp tục chứ? (y/n): ")
        if tiep_tuc.lower()=="y":
            return True
        elif tiep_tuc.lower()=="n":
            print("==> Vô cùng cảm ơn bạn đã sử dụng chương trình ^^")
            print("==> Cảm ơn bạn sử dụng chúng tôi, tạm biệt!!")
            return False
while True:
    print("\t"+"|", "Xin vui lòng chọn:","\t"*7+"|")
    print("\t"+"|", "1. Xem lịch","\t"*8+"|")
    print("\t"+"|", "2. Tính lương","\t"*7+"|")
    print("\t"+"|", "3. Xem lương","\t"*8+"|")
    print("\t"+"|", "4. Xem thông tin nhân viên","\t"*6+"|")
    print("\t"+"|", "5. Tính điểm của học sinh","\t"*6+"|")
    print("\t"+"|", "6. Thoát khỏi chương trình","\t"*6+"|")
    print("\t"+"|"+"\t"*9+"|")
    print("\t"+"|"+"\t"*9+"|")
    print("\t"+"|"+"_"*70+"|")
    lua_chon=input("Nhập lựa chọn của bạn << không nhập bằng chữ >>:  ")
    if lua_chon=="1":
        while True: 
            nhap_thang=int(input("Nhập tháng muốn biết << không nhập bằng chữ >>: "))
            nhap_nam=int(input("Vui lòng nhập năm << không nhập bằng chữ >>: "))
            if 1<=nhap_thang<=12 and nhap_nam>0:
                break
        Ket_qua=dayofmonth(nhap_thang,nhap_nam)
        print(f"==>>Tháng {nhap_thang} của năm {nhap_nam} {Ket_qua}")
        if not hoi_tiep_tuc():
            break

# Hiển thị tính lương
    elif lua_chon=="2":
            so_gio=float(input("Nhập số giờ bạn đã làm << không nhập bằng chữ >>: "))
            luong=int(input("Nhập số lương của bạn << không nhập bằng chữ >>: "))
            tong_luong=tinh_luong(so_gio, luong)
            print(f"Tổng số lương của bạn sau {so_gio:.0f} giờ đã làm là: {tong_luong:,.0f} VNĐ")
            if not hoi_tiep_tuc():
                break

# Hiển thị xem lương               
    elif lua_chon=="3":
        so_luong=int(input("Nhập số lượng nhân viên << không nhập bằng chữ >>: "))
        danh_sach=danh_sach_luong(so_luong)
        danh_sach=sap_xep_luong(danh_sach)
        print("==>Danh sách lương của nhân viên theo thứ tự tăng dần")   
        for luong_nhan_vien in danh_sach:
            print(f"{luong_nhan_vien:,.0f} VNĐ")
        if not hoi_tiep_tuc():
            break

# Hiển thị thông tin 
    elif lua_chon=="4":
        nhap_ten=input("Nhập HỌ VÀ TÊN đẩy đủ của bạn vào :)) : ").title( )
        ten_lot, ten, nhap_ten= thong_tin_nhanvien(nhap_ten)   
        print(f"Họ và tên lót của nhân viên là: {ten_lot}")
        print(f"Tên của nhân viên là: {ten}")
        print(f"Họ và tên đầy đủ của nhân viên là: {nhap_ten}") 
        if not hoi_tiep_tuc():
            break

# Hiển thị điểm trung bình
    elif lua_chon=="5":
        so_mon, tong_he_so, diem_tb=diem_trung_binh() 
        print("==>Tổng số môn học của bạn là:",so_mon)
        print("==>Tổng số hệ số của bạn là:", tong_he_so)
        print(f"==> Điểm trung bình của {so_mon} môn là: {diem_tb:.2f}")
        if not hoi_tiep_tuc():
            break

# Thoát chương trình
    elif lua_chon=="6":
        import sys
        print("Bạn thật sự muốn thoát chứ?: ")
        hoi_lai=input("Nhập đáp án chính xác của bạn (y/n): ")
        if hoi_lai.lower()=="y":
            print("Đợi một chút!")
            print("Chúng tôi xin phép khảo sát một chút! Nhanh thôi!!")
            hoi_tham=input("umm...Bạn hài lòng với giao diện này chứ? >_< (y/n): ")     
            if hoi_tham.lower()=="y":
                print("==> Hoan hô!! *tung bông tung bông*")
            elif hoi_tham.lower()=="n":
                print("==> Đừng giận, uống nước đi ha!!")
            else:
                print("==> Bạn không muốn chia sẻ cảm xúc à...?  :<<<")
            print("Được rồi, tạm biệt, hẹn gặp lại !!")
            print("Chúc có những ngày tốt lành!!")
            print("------------------END----------------")
            sys.exit()
 
             