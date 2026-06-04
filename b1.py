# Vì String trong Python là immutable (bất biến).
# Các hàm xử lý chuỗi như .strip(), .title(), .upper(), .lower()
# KHÔNG sửa trực tiếp chuỗi gốc, mà trả về một chuỗi MỚI.
# Do đó muốn thay đổi giá trị, phải GÁN LẠI biến.

# Ví dụ sai:
# raw_diagnosis.strip()
# raw_diagnosis.title()
#
# Ví dụ đúng:
# raw_diagnosis = raw_diagnosis.strip().title()

# raw_diagnosis = raw_diagnosis.strip()
# raw_diagnosis = raw_diagnosis.title()
#
# Hoặc gọn hơn:
# raw_diagnosis = raw_diagnosis.strip().title()

# extend() duyệt từng phần tử của đối tượng truyền vào.
# Với String, mỗi phần tử là 1 ký tự → list bị "vỡ vụn".
#
# Ví dụ:
# lst.extend("ABC")  →  ['A', 'B', 'C']

# Dùng append() để thêm 1 phần tử duy nhất vào list.
#
# Ví dụ đúng:
# current_list.append("Viem Phe Quan")
#
# Kết quả: ["Sot Xuat Huyet", "Viem Phe Quan"]


# Danh sach chan đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sot Xuat Huyết"]

# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Chuẩn hóa tên bệnh
    diagnosis = raw_diagnosis.strip().title()

    # Thêm vào danh sách nếu chưa có
    if diagnosis not in current_list:
        current_list.append(diagnosis)

    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = " viEm phE QUan"

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)
