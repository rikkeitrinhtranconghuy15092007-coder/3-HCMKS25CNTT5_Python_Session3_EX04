"""
CHƯƠNG TRÌNH: HỆ THỐNG KHAI BÁO SỐ LƯỢNG NHÂN SỰ MỚI - TECHCORP
Yêu cầu: Chỉ chấp nhận số nguyên dương (> 0)
"""

print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")

while True:
    try:
        # Nhập dữ liệu từ HR
        so_luong_str = input("\nVui lòng nhập số lượng nhân sự mới trong tháng này: ").strip()
        
        # Chuyển sang số nguyên
        so_luong = int(so_luong_str)
        
        # Kiểm tra điều kiện nghiệp vụ
        if so_luong > 0:
            print(f"\n[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {so_luong} nhân sự mới!")
            break
        elif so_luong == 0:
            print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.")
        else:
            print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.")
            
    except ValueError:
        print("[LỖI] Vui lòng nhập một số nguyên hợp lệ (không nhập chữ hoặc ký tự đặc biệt)!")

print("\n--- CHƯƠNG TRÌNH KẾT THÚC ---")