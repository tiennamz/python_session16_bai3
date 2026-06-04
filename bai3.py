patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

'''
*** Chức năng 1: Hiển thị danh sách bệnh nhân

Hàm đề xuất: display_patients(patient_list)

Khi người dùng chọn 1, truyền danh sách hiện tại vào hàm để in ra.

Trường hợp danh sách đang có dữ liệu
Nhập lựa chọn của bạn: 1
----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----
1. Mã: BN001 | Tên: Nguyen Van A | Giới tính: Nam | Bệnh: Viem Phoi
2. Mã: BN002 | Tên: Tran Thi B   | Giới tính: Nu  | Bệnh: Sot Xuat Huyet
Trường hợp danh sách rỗng
Nhập lựa chọn của bạn: 1
Hiện không có bệnh nhân nào đang điều trị. 
'''
def display_patients(patient_list):
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị. ")
        return
    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    for index, patient in enumerate(patient_list, start=1):
        print(f"{index}. Mã: {patient[0]:<7} | Tên: {patient[1]:<15} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")

'''
*** Chức năng 2: Tiếp nhận bệnh nhân mới

Hàm đề xuất: add_patient(patient_list)

Yêu cầu người dùng nhập lần lượt: Mã BN, Tên BN, Giới tính, Chẩn đoán bệnh.

Yêu cầu dùng hàm phụ trợ (Helper function): * Viết hàm validate_gender(gender_input) nhận vào chuỗi giới tính, loại bỏ khoảng trắng thừa, chuyển về chữ thường. Nếu là "nam" hoặc "nu", trả về True, ngược lại trả về False.

Chuẩn hóa chuỗi (Bắt buộc):

Mã bệnh nhân: Xóa khoảng trắng 2 đầu và viết hoa toàn bộ (BN003).
Tên bệnh nhân: Xóa khoảng trắng dư thừa, viết hoa chữ cái đầu mỗi từ (Title case).
Chẩn đoán bệnh: Viết hoa chữ cái đầu tiên của câu (Capitalize).
Nếu hợp lệ, gói 4 thông tin thành một list con, dùng .append() thêm vào danh sách và thông báo "Tiếp nhận bệnh nhân thành công!".
'''
def find_patient_index(id_inp, patient_list):
    for index, patient in enumerate(patient_list):
        if id_inp == patient[0]:
            return index
        
    return -1

def validate_gender(gender_input):
    gender = ("Nam", "Nu")
    if gender_input not in gender:
        return False
    else:
        return True
    
    
def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    id_inp = input("Nhập mã bệnh nhân: ").strip().upper()
    if  not id_inp:
        print("Mã bệnh nhân không được để trống!")
        return
    elif find_patient_index(id_inp, patient_list) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return
    name_inp = input("Nhập tên bệnh nhân: ").strip().title()
    gender_input = input("Nhập giới tính Nam/Nu: ").strip().title()
    if not validate_gender(gender_input):
        print("Giới tính không hợp lệ!!!")
        return
    sick = input("Nhập chẩn đoán bệnh: ").strip().capitalize()
    
    new_patient = [id_inp, name_inp, gender_input, sick]
    patient_list.append(new_patient)
    print("Tiếp nhận bệnh nhân thành công!")


'''
*** Chức năng 3: Cập nhật chẩn đoán bệnh theo mã BN

Hàm đề xuất: update_diagnosis(patient_list)

Yêu cầu nhập mã bệnh nhân cần cập nhật.

Yêu cầu dùng hàm phụ trợ: Viết hàm find_patient_index(patient_list, patient_id) lặp qua danh sách, so sánh mã BN (nhớ xóa khoảng trắng và viết hoa trước khi so sánh). Trả về chỉ mục (index) của bệnh nhân trong list lớn, nếu không thấy trả về -1.

Nếu tìm thấy (index khác -1), cho phép người dùng nhập chẩn đoán mới. (Chẩn đoán mới cũng phải được chuẩn hóa chuỗi). Cập nhật lại phần tử thứ 3 (index 3) của list con tương ứng.

Nếu không thấy, thông báo: "Không tìm thấy hồ sơ mang mã [Mã BN]!"
'''
def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    id_inp = input("Nhập mã bệnh nhân: ").strip().upper()
    if  not id_inp:
        print("Mã bệnh nhân không được để trống!")
        return
    elif find_patient_index(id_inp, patient_list) == -1:
        print(f"Không tìm thấy hồ sơ mang mã {id_inp}!")
        return
    index = find_patient_index(id_inp, patient_list)
    name_inp = input("Nhập tên bệnh nhân: ").strip().title()
    gender_input = input("Nhập giới tính Nam/Nu: ").strip().title()
    if not validate_gender(gender_input):
        print("Giới tính không hợp lệ!!!")
        return
    sick = input("Nhập chẩn đoán bệnh: ").strip().capitalize()
    if not sick:
        print("Chẩn đoán bệnh không được để trống!")
        return
    patient_list[index][1] = name_inp
    patient_list[index][2] = gender_input
    patient_list[index][3] = sick
    
    print("Cập nhật chẩn đoán bệnh thành công!")
    
'''
Hàm đề xuất: search_by_disease(patient_list)

Yêu cầu người dùng nhập từ khóa tên bệnh (ví dụ: "viem", "Sot").

Duyệt qua toàn bộ danh sách. Sử dụng toán tử in và các hàm chuyển đổi chữ thường .lower() để tìm kiếm linh hoạt (không phân biệt hoa/thường).

In ra màn hình danh sách các bệnh nhân mắc bệnh chứa từ khóa đó.

Cuối cùng in ra tổng số lượng: "Có tổng cộng {số lượng} bệnh nhân mắc bệnh liên quan đến '{từ khóa}'."
'''
def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    search_inp = input("Nhập từ khóa tên bệnh: ").lower()
    if not search_inp:
        print("Từ khóa tìm kiếm không được để trống!")
        return
    search_list = [patient for patient in patient_list if patient[3].lower().find(search_inp) != -1]
    if not search_list:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
        return
    display_patients(search_list)
    print(f"Có tổng cộng {len(search_list)} bệnh nhân mắc bệnh liên quan đến '{search_inp}'.")

def main():
    while True:
        choice = input("""
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình
=============================================
Nhập lựa chọn của bạn: """)
        if choice.isdigit():
            choice = int(choice)
        else:
            print("Hãy nhập số nguyên 1-5")
            continue
        
        match choice:
            case 1:
                display_patients(patients)
                
            case 2:
                add_patient(patients)
                
            case 3:
                update_diagnosis(patients)
                
            case 4:
                search_by_disease(patients)
                
            case 5:
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
                
main()