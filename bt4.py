from datetime import datetime


patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]


def display_menu():
    """
    Hiển thị menu chính.
    """
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
    print("1. Xem danh sách hồ sơ bệnh án")
    print("2. Thêm hồ sơ bệnh nhân mới")
    print("3. Cập nhật chẩn đoán theo Mã BN")
    print("4. Báo cáo phân loại theo độ tuổi")
    print("5. Thoát chương trình")
    print("==================================================")


def find_patient_index(records, patient_id):
    """
    Tìm vị trí bệnh nhân theo mã.
    """
    patient_id = patient_id.strip().upper()

    for index, record in enumerate(records):
        if record.startswith(patient_id + "-"):
            return index

    return -1


def validate_birth_year(year_str):
    """
    Kiểm tra năm sinh hợp lệ.
    """
    current_year = datetime.now().year

    if not year_str.isdigit():
        return False

    year = int(year_str)

    return 1900 <= year <= current_year


def display_records(records):
    """
    Hiển thị danh sách bệnh án.
    """
    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    print("\n--- DANH SÁCH BỆNH NHÂN --------------------------------------------")

    for i, record in enumerate(records, start=1):
        patient_id, name, birth_year, diagnosis = record.split("-")

        print(
            f"{i}. [{patient_id}] "
            f"{name:<20} | "
            f"Năm sinh: {birth_year} | "
            f"Chẩn đoán: {diagnosis}"
        )

    print("-------------------------------------------------------------------")


def add_patient(records):
    """
    Thêm hồ sơ bệnh nhân mới.
    """
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if find_patient_index(records, patient_id) != -1:
        print("\nMã bệnh nhân đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ")
    name = name.replace("-", " ")
    name = name.strip().title()

    while True:
        birth_year = input("Nhập năm sinh: ").strip()

        if validate_birth_year(birth_year):
            break

        print("\nNăm sinh không hợp lệ, vui lòng nhập lại!")

    diagnosis = input("Nhập chẩn đoán: ")
    diagnosis = diagnosis.replace("-", " ")
    diagnosis = diagnosis.strip().capitalize()

    new_record = "-".join([
        patient_id,
        name,
        birth_year,
        diagnosis
    ])

    records.append(new_record)

    print("\nThêm hồ sơ bệnh nhân thành công!")
    print("Dữ liệu được lưu là:")
    print(new_record)


def update_diagnosis(records):
    """
    Cập nhật chẩn đoán theo mã BN.
    """
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")

    patient_id = input(
        "Nhập mã bệnh nhân cần cập nhật: "
    ).strip().upper()

    index = find_patient_index(records, patient_id)

    if index == -1:
        print(f"\nKhông tìm thấy bệnh nhân mang mã {patient_id}!")
        return

    parts = records[index].split("-")

    print(f"\nTìm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")

    diagnosis = input("Nhập chẩn đoán mới: ")

    diagnosis = diagnosis.replace("-", " ")
    diagnosis = diagnosis.strip().capitalize()

    parts[3] = diagnosis

    records[index] = "-".join(parts)

    print("\nCập nhật chẩn đoán thành công!")
    print("Dữ liệu mới được lưu:")
    print(records[index])


def generate_age_report(records):
    """
    Báo cáo phân loại theo độ tuổi.
    """
    current_year = datetime.now().year

    children = 0
    adult = 0
    elderly = 0

    for record in records:
        parts = record.split("-")

        birth_year = int(parts[2])

        age = current_year - birth_year

        if age < 16:
            children += 1

        elif age <= 60:
            adult += 1

        else:
            elderly += 1

    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    print(f"Trẻ em: {children} bệnh nhân")
    print(f"Trưởng thành: {adult} bệnh nhân")
    print(f"Người cao tuổi: {elderly} bệnh nhân")
    print("--------------------------------------")


def main():
    """
    Hàm điều khiển chương trình.
    """
    while True:
        display_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_records(patient_records)

        elif choice == "2":
            add_patient(patient_records)

        elif choice == "3":
            update_diagnosis(patient_records)

        elif choice == "4":
            generate_age_report(patient_records)

        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()
    from datetime import datetime


patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]


def display_menu():
    """
    Hiển thị menu chính.
    """
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
    print("1. Xem danh sách hồ sơ bệnh án")
    print("2. Thêm hồ sơ bệnh nhân mới")
    print("3. Cập nhật chẩn đoán theo Mã BN")
    print("4. Báo cáo phân loại theo độ tuổi")
    print("5. Thoát chương trình")
    print("==================================================")


def find_patient_index(records, patient_id):
    """
    Tìm vị trí bệnh nhân theo mã.
    """
    patient_id = patient_id.strip().upper()

    for index, record in enumerate(records):
        if record.startswith(patient_id + "-"):
            return index

    return -1


def validate_birth_year(year_str):
    """
    Kiểm tra năm sinh hợp lệ.
    """
    current_year = datetime.now().year

    if not year_str.isdigit():
        return False

    year = int(year_str)

    return 1900 <= year <= current_year


def display_records(records):
    """
    Hiển thị danh sách bệnh án.
    """
    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    print("\n--- DANH SÁCH BỆNH NHÂN --------------------------------------------")

    for i, record in enumerate(records, start=1):
        patient_id, name, birth_year, diagnosis = record.split("-")

        print(
            f"{i}. [{patient_id}] "
            f"{name:<20} | "
            f"Năm sinh: {birth_year} | "
            f"Chẩn đoán: {diagnosis}"
        )

    print("-------------------------------------------------------------------")


def add_patient(records):
    """
    Thêm hồ sơ bệnh nhân mới.
    """
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if find_patient_index(records, patient_id) != -1:
        print("\nMã bệnh nhân đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ")
    name = name.replace("-", " ")
    name = name.strip().title()

    while True:
        birth_year = input("Nhập năm sinh: ").strip()

        if validate_birth_year(birth_year):
            break

        print("\nNăm sinh không hợp lệ, vui lòng nhập lại!")

    diagnosis = input("Nhập chẩn đoán: ")
    diagnosis = diagnosis.replace("-", " ")
    diagnosis = diagnosis.strip().capitalize()

    new_record = "-".join([
        patient_id,
        name,
        birth_year,
        diagnosis
    ])

    records.append(new_record)

    print("\nThêm hồ sơ bệnh nhân thành công!")
    print("Dữ liệu được lưu là:")
    print(new_record)


def update_diagnosis(records):
    """
    Cập nhật chẩn đoán theo mã BN.
    """
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")

    patient_id = input(
        "Nhập mã bệnh nhân cần cập nhật: "
    ).strip().upper()

    index = find_patient_index(records, patient_id)

    if index == -1:
        print(f"\nKhông tìm thấy bệnh nhân mang mã {patient_id}!")
        return

    parts = records[index].split("-")

    print(f"\nTìm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")

    diagnosis = input("Nhập chẩn đoán mới: ")

    diagnosis = diagnosis.replace("-", " ")
    diagnosis = diagnosis.strip().capitalize()

    parts[3] = diagnosis

    records[index] = "-".join(parts)

    print("\nCập nhật chẩn đoán thành công!")
    print("Dữ liệu mới được lưu:")
    print(records[index])


def generate_age_report(records):
    """
    Báo cáo phân loại theo độ tuổi.
    """
    current_year = datetime.now().year

    children = 0
    adult = 0
    elderly = 0

    for record in records:
        parts = record.split("-")

        birth_year = int(parts[2])

        age = current_year - birth_year

        if age < 16:
            children += 1

        elif age <= 60:
            adult += 1

        else:
            elderly += 1

    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    print(f"Trẻ em: {children} bệnh nhân")
    print(f"Trưởng thành: {adult} bệnh nhân")
    print(f"Người cao tuổi: {elderly} bệnh nhân")
    print("--------------------------------------")


def main():
    """
    Hàm điều khiển chương trình.
    """
    while True:
        display_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_records(patient_records)

        elif choice == "2":
            add_patient(patient_records)

        elif choice == "3":
            update_diagnosis(patient_records)

        elif choice == "4":
            generate_age_report(patient_records)

        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()