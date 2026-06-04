# 1. CẤU TRÚC DỮ LIỆU :
#    - Sử dụng List of Lists (Mảng chứa mảng).
#    - Định dạng 1 bệnh nhân: [Mã BN (str), Tên BN (str), Giới tính (str), Bệnh (str)]

# 2. CÁC HÀM PHỤ TRỢ :
#    - validate_gender(gender_input) -> bool: Chuẩn hóa chuỗi và chặn lỗi nhập sai giới tính (chỉ nhận nam/nu).
#    - find_patient_index(patient_list, patient_id) -> int: Dùng next() + enumerate() để quét danh sách. Trả về vị trí (index) nếu thấy, trả về -1 nếu không tồn tại.
#    - format_patient_info(patient, index) -> str: Căn lề và định dạng chuỗi hiển thị 1 bệnh nhân để tái sử dụng ở nhiều nơi.

# 3. CÁC HÀM NGHIỆP VỤ CHÍNH:
#    - display_patients(patient_list): In danh sách kết hợp List Comprehension.
#    - add_patient(patient_list): Bắt bẫy nhập liệu rỗng, chặn trùng ID, chuẩn hóa chuỗi (.upper, .title, .capitalize) và .append() vào gốc.
#    - update_diagnosis(patient_list): Dùng index tìm được để truy xuất chính xác vào bộ nhớ và sửa đè dữ liệu bệnh mới.
#    - search_by_disease(patient_list): Dùng List Comprehension (if từ_khóa in bệnh) để lọc và in kết quả không phân biệt hoa/thường.

patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]
def validate_gender(gender_input: str) -> bool:
    """Kiểm tra giới tính

    Args:
        gender_input (_type_): input người dùng

    Returns:
        bool: True/False nếu không nằm trong nam/nu
    """
    return gender_input.strip().lower() in ['nam','nu']

def find_patient_index(patient_list: list, patient_id: str) -> bool:
    """Kiểm tra ID bệnh nhân

    Args:
        patient_list (list): Danh sách bệnh nhân
        patient_id (str): ID bệnh nhân

    Returns:
        bool: Nếu có thì true không thì false
    """
    return next((i for i, patient in enumerate(patient_list) if patient[0] == patient_id), -1)
    

def format_patient_info(patient: list, index: int) -> str:
    """hàm chuyển đổi chuỗi bệnh nhân đúng format do tôi tự nghĩ không phải là do AI

    Args:
        patient (list): Danh sách bệnh nhân truyền và
        index (int): chỉ số index

    Returns:
        string: Trả vè chuỗi bệnh nhân đã format 
    """
    return f"{index}. Mã BN: {patient[0]: <7} | Tên: {patient[1]: <20} | Giới tính: {patient[2]: <5} | Bệnh: {patient[3]}"

def display_patients(patient_list: list):
    """In ra danh sách bệnh nhân

    Args:
        patient_list (list): Danh sách bệnh nhân truyền vào
    """
    if not patient_list:
        print("Danh sách hiện đang trống")
        return
    
    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")

    formatted_list = [format_patient_info(p,i) for i, p in enumerate(patient_list,start=1)]

    print("\n".join(formatted_list))

def add_patient(patient_list: list):
    """Hàm add bệnh nhân

    Args:
        patient_list (list): Danh sách bệnh nhân
    """
    print("\n--- TIẾP NHẬN BỆNH NHÂN MỚI ---")

    while True:
        patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

        if not patient_id:
            print("Mã bệnh nhân không được để trống")
            continue
        if find_patient_index(patient_list, patient_id) != -1:
            print("Mã bệnh nhân đã tồn tại")
            continue
        break

    while True:
        patient_name = input("Nhập tên bệnh nhân: ").strip().title()

        if not patient_name:
            print("Tên bệnh nhân không được để trống")
            continue
        break

    while True:
        gender = input("Nhập giới tính bệnh nhân (nam/nu): ")

        if not validate_gender(gender):
            print("Giới tính không hợp lệ yêu cầu nhập lại!")
            continue
        break

    while True:
        diagnosis = input("Nhập chuẩn đoán bệnh: ").capitalize()

        if not diagnosis:
            print("Chuẩn đoán bệnh không được để trống")
            continue
        break

    patient_list.append([patient_id, patient_name, gender.capitalize(), diagnosis])
    print("\nTiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    patient_id = input("Nhập id bệnh nhân: ").strip().upper()

    if not patient_id:
        print("Mã bệnh nhân không được để trống")
        return

    index = find_patient_index(patient_list, patient_id)

    if index == -1:
        print("Không tìm thấy hồ sơ mang mã")
        return
    
    patient = patient_list[index]

    print(f"Tìm thấy bệnh nhân mã {patient_id}")
    print(f"Chuẩn đoán hiện tại: {patient[3]}")

    while True:
        new_diagnosis = input("Nhập chuẩn đoán mới: ").strip().title()

        if not new_diagnosis:
            print("Chuẩn đoán không được để trống")
            continue
        patient[3] = new_diagnosis.capitalize()
        print("Cập nhật chẩn đoán bệnh thành công!")
        break

def search_by_disease(patient_list: list):
    print("\n--- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH ---")
    
    keyword = input("Nhập từ khóa tên bệnh: ").strip().lower()

    if not keyword:
        print("Từ khóa không được để trống")
        return
    
    results = [p for p in patient_list if keyword in p[3].lower()]

    if not results:
        print("Không tìm thấy")
    else:
        print("\n KẾT QUẢ TÌM KIẾM")

        formatted_results = [format_patient_info(p,i) for i,p in enumerate(results,start=1)]
        print("\n".join(formatted_results))
        print(f"Có tổng cộng {len(results)} bệnh nhân liên quan đến {keyword}.")

def main():
    while True:
        choice = input("""\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình
===========================================
Nhập lựa chọn của bạn: """)

        match choice:
            case '1':
                display_patients(patients)
            
            case '2':
                add_patient(patients)
            
            case '3':
                update_diagnosis(patients)
            
            case '4':
                search_by_disease(patients)

            case '5':
                print("Đang thoát chương trình")
                break
            
            case _:
                print("Lựa chọn sai yêu cầu chọn lại")

main()