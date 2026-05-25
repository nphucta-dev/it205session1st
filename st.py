"""
Bảng thiết kế dữ liệu:
Tên biến (snake_case)Nội dung inputKiểu mong muốnpatient_nameHọ và tên bệnh nhânstrpatient_idMã bệnh nhân (VD: BN1024)strbody_temperatureNhiệt độ cơ thể (VD: 37.5)floatheart_rateNhịp tim (VD: 85)intbody_weightCân nặng (VD: 60.5)float
"""


# --- KHỐI KHỞI TẠO ---
print("=" * 55)
print("   CHÀO MỪNG ĐẾN KIOSK THU THẬP THÔNG TIN BỆNH NHÂN")
print("=" * 55)


# --- KHỐI THU THẬP DỮ LIỆU ---
patient_name     = input("Họ và tên bệnh nhân       : ")
patient_id       = input("Mã bệnh nhân (VD: BN1024) : ")
body_temperature = input("Nhiệt độ cơ thể (VD: 37.5): ")
heart_rate       = input("Nhịp tim (VD: 85)          : ")
body_weight      = input("Cân nặng kg (VD: 60.5)     : ")


# --- KHỐI XỬ LÝ ÉP KIỂU ---
body_temperature = float(body_temperature)   # str → float
heart_rate       = int(heart_rate)           # str → int
body_weight      = float(body_weight)        # str → float


# --- KHỐI HIỂN THỊ ---

# Phiếu khám bệnh điện tử
print("\n" + "=" * 55)
print("          PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print("=" * 55)
print(f"  Họ và tên   : {patient_name}")
print(f"  Mã bệnh nhân: {patient_id}")
print(f"  Nhiệt độ    : {body_temperature} °C")
print(f"  Nhịp tim    : {heart_rate} nhịp/phút")
print(f"  Cân nặng    : {body_weight} kg")
print("=" * 55)

# Log hệ thống (dành cho IT)
print("\n--- LOG HỆ THỐNG ---")
print(f"  patient_name     = {patient_name!r:<20} | {type(patient_name)}")
print(f"  patient_id       = {patient_id!r:<20} | {type(patient_id)}")
print(f"  body_temperature = {body_temperature:<20} | {type(body_temperature)}")
print(f"  heart_rate       = {heart_rate:<20} | {type(heart_rate)}")
print(f"  body_weight      = {body_weight:<20} | {type(body_weight)}")
print("--------------------")
print("✅ Dữ liệu hợp lệ. Kiosk sẵn sàng!")