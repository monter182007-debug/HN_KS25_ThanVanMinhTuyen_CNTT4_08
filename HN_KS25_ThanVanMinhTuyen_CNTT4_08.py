# Ham validate dinh muc ly thuyet
def input_định_mức():
    while True:
        try:
            dinh_muc= float(input("Nhập vào định mức lý thuyết: "))
            if dinh_muc > 0:
                return dinh_muc
            print("Lỗi: Định mực phải lớn hơn 0")

        except ValueError:
            print("Định mức phải là số thực hoặc số nguyên")
# Ham validate tong_km
def input_tong_km():
    while True:
        try:
            tong_km = float(input("Nhập vào tổng số km đã di chuyển: ").strip())
            if tong_km >= 0:
                return tong_km
            print("Lỗi: Tổng km phải là số >= 0 ")
        except ValueError:
            print("Vui lòng nhập vào các só")
# Ham validate Tổng số nhiên liệu
def input_tong_nhien_lieu():
    while True:
        try:
            tong_nhien_lieu = float(input("Nhập vào tổng số nhiên liệu đã tiêu thụ: ").strip())
            if tong_nhien_lieu >= 0:
                return tong_nhien_lieu
            print("Lỗi: Tổng km phải là số >= 0 ")
        except ValueError:
            print("Vui lòng nhập vào các só")
# Ham in chuc nang 1
def display_car(car_list):
    print("=== CHỨC NĂNG HIỂN THỊ DANH SÁCH ĐỘI XE ===")

    if not car_list:
        print("Danh sách phương tiện đang trống")
        return

    print(f"{"Mã XE":<8} | {"Biển số (Tài xế)":<30} | {"Định mức":<10} | {"Số km chạy":<15} | {"Nhiên liệu tiêu thụ":<30} | {"Chênh lệch":<10} | {"Trạng thái hiệu suất"}")
    print("="*140)
    for car in car_list:
        print(f"{car["id"]:<8} | {car["biển_số"]:<30} | {car["định_mức"]:<10} | {car["tổng_quãng_đường"]:<15} | {car["tổng_nhiên_liệu"]:<30} | {car["chỉ_số_tiêu_hao"]:<10} | {car["trạng_thái"]}")

    print("="*140)

#Ham tim id xe
def find_id_by_car(car_list,id):
    clean_id = id.strip().upper()
    for car in car_list:
        if car["id"] == clean_id:
            return car
        return None
# Ham xu ly tieu thu case 7
def trang_thai(chỉ_số_tiêu_hao):
    if chỉ_số_tiêu_hao <0 :
        return "Tiết kiệm"
    elif chỉ_số_tiêu_hao <2:
        return "Tiêu chuẩn"
    elif chỉ_số_tiêu_hao < 8:
        return "Tiêu hao cao"
    else:
        return "Quá tải"
#Ham in chuc nang case 2
def add_car(car_list):
    print("=== CHỨC NĂNG THÊM XE VÀO DANH SÁCH ĐỘI XE ===")
    id_input = input("Nhập vào mã phương tiện cần thêm: ")
    if not id_input:
        print("Lỗi: Vui lòng không để trống ID")
        return
    if find_id_by_car(car_list,id_input) is not None:
        print("Lỗi: Mã phương tiện không được trùng lặp")
        return
    id_new = id_input.strip().upper()
    bien_so= input("Nhập vào biến số phương tiện: ").strip()
    if not bien_so:
        print("Thông tin biển số không được để trống")
        return
    
    dinh_muc = input_định_mức()
    tong_quang_duong=input_tong_km()
    tong_nhien_lieu= input_tong_nhien_lieu()
    tieu_thu_ly_thuyet =round((tong_quang_duong * dinh_muc)/100,1)
    chi_so_tieu_hao= tong_nhien_lieu - tieu_thu_ly_thuyet 
    status = trang_thai(chi_so_tieu_hao)

    new_car={
            "id":id_new,
            "biển_số":bien_so,
            "định_mức":dinh_muc,
            "tổng_quãng_đường":tong_quang_duong,
            "tổng_nhiên_liệu":tong_nhien_lieu,
            "chỉ_số_tiêu_hao":chi_so_tieu_hao,
            "trạng_thái":status
    }
    car_list.append(new_car)
    print("Thêm thành công phương tiện vào danh sách")

# Ham in chuc nang 3
def update_car(car_list):
    print("=== CHỨC NĂNG CẬP NHẬT XE ===")
    id_input =input("Nhập vào mã xe cần cập nhật: ")
    if not id_input:
        print("Lỗi: Vui lòng không để trống")
        return
    is_found = find_id_by_car(car_list,id_input)
    if is_found is None:
        print("Lỗi: Không tìm thấy mã xe")
        return
    
    print(f"Tiến hành cập nhật xe {is_found["biển_số"]}")
    dinh_muc = input_định_mức()
    tong_quang_duong=input_tong_km()
    tong_nhien_lieu= input_tong_nhien_lieu()
    tieu_thu_ly_thuyet =round((tong_quang_duong * dinh_muc)/100,1)
    chi_so_tieu_hao= tong_nhien_lieu - tieu_thu_ly_thuyet 
    status = trang_thai(chi_so_tieu_hao)

    is_found["định_mức"] =dinh_muc
    is_found["tổng_quãng_đường"]=tong_quang_duong
    is_found["tổng_nhiên_liệu"]=tong_nhien_lieu
    is_found["chỉ_số_tiêu_hao"]= chi_so_tieu_hao
    is_found["trạng_thái"]=status

    print("Đã cập nhật phương tiện thành công")

# Ham in chuc nang 4
def del_car(car_list):
    print("=== CHỨC NĂNG XÓA XE KHỎI DANH SÁCH == ")
    del_id = input("Nhập vào mã xe cần xóa: ")
    confirm = input("Bạn có chắc muốn xóa phương tiện này khỏi đội xe không? (Y/N): ").strip().upper()
    if confirm == "Y":
        target_student= find_id_by_car(car_list,del_id)
        if target_student is not None:
            car_list.remove(target_student)
        else:
            print("Lỗi: Không tìm thấy mã xe hợp lệ")
    else:
        print("Đã hoàn tác việc xóa")
# Ham in chuc nâng 5
def search_car(car_list):
    print("=== CHỨC NĂNG TÌM KIẾM XE TRONG DANH SÁCH ===")
    key_word=input("Nhập vào từ khóa cần tìm kiếm: ").strip().lower()
    result =[]
    for car in car_list:
        if car["id"].lower() == key_word or key_word in car["biển_số"].lower():
            result.append(car)
    if result:
        display_car(result)
    else:
        print("Không tìm thấy xe nào hợp lệ")

# Ham in chuc nang 6
def count_car(car_list):
    count_tk= 0
    count_tc=0
    count_th=0
    count_qt=0
    for car in car_list:
        if car["trạng_thái"] == "Tiết kiệm":
            count_tk+=1
        elif car["trạng_thái"] == "Tiêu chuẩn":
            count_tc+=1
        elif car["trạng_thái"] == "Tiêu hao cao":
            count_th+=1
        elif car["trạng_thái"] == "Quá tải":
            count_qt+=1
    
    print(f"Số lượng xe trạng thái tiệt kiệm: {count_tk} xe")
    print(f"Số lượng xe trạng thái tiêu chuẩn: {count_tc} xe")
    print(f"Số lượng xe trạng thái tiêu hao cao: {count_th} xe")
    print(f"Số lượng xe trạng thái Quá tải: {count_qt} xe")


# Ham in chuc nang Menu
def main():
    car_list=[
        {
            "id":"XE001",
            "biển_số":"29C-12345 (Tài A)",
            "định_mức":12,
            "tổng_quãng_đường":500,
            "tổng_nhiên_liệu":65,
            "chỉ_số_tiêu_hao":5.0,
            "trạng_thái":"Tiêu hao cao"
        }
        ,
         {
            "id":"XE001",
            "biển_số":"29C-12345 (Tài A)",
            "định_mức":12,
            "tổng_quãng_đường":500,
            "tổng_nhiên_liệu":65,
            "chỉ_số_tiêu_hao":5.0,
            "trạng_thái":"Tiêu hao cao"
        }
        ,
         {
            "id":"XE001",
            "biển_số":"29C-12345 (Tài A)",
            "định_mức":12,
            "tổng_quãng_đường":500,
            "tổng_nhiên_liệu":65,
            "chỉ_số_tiêu_hao":5.0,
            "trạng_thái":"Tiêu hao cao"
        }
    ]

    while True:
        print("=== Quản lý thông tin các phương tiện giao hàng ===")
        print("1. Hiển thị danh sách đội xe")
        print("2. Bổ sung xe mới vào đội")
        print("3. Cập nhật nhật ký hành trình")
        print("4. Xóa xe khỏi đội quản lý")
        print("5. Tìm kiếm phương tiện")
        print("6. Thống kê hiệu suất hạm đội")
        print("7. Thoát chương trình")

        choice= input("Nhập vào lựa chọn của bạn(1-7): ").strip()

        if choice =="1":
            display_car(car_list)
        elif choice =="2":
            add_car(car_list)
        elif choice =="3":
            update_car(car_list)
        elif choice =="4":
            del_car(car_list)
        elif choice =="5":
            search_car(car_list)
        elif choice =="6":
            count_car(car_list)
        elif choice =="7":
            print("Thoát chương trình. Tạm biệt!")
            break
        else:
            print("Vui lòng chỉ chọn từ 1 đến 7!")
main()