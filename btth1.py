def input_raw_logs():
    print("\n--- NHẬP DỮ LIỆU LOG THÔ ---")
    print("Nhập từng dòng log (định dạng: thời_gian, mức_độ, ip, thông_điệp).")
    print("Nhấn Enter (để trống) để kết thúc nhập.")
    raw_list = []
    while True:
        line = input("Dòng log: ").strip()
        if not line:
            break
        raw_list.append(line)
    
   
    if not raw_list:
        raw_list = [
            "  2026-06-05 08:30:00, info, 192.168.1.100, System startup  ",
            "2026-06-05 08:31:15,error,10.0.0.5,Database connection failed",
            "   ",  
            "2026-06-05 08:32:02,warning, 172.16.254.1 ,Disk space running low",
            "2026-06-05 08:33:50,critical,192.168.1.50,Brute force attack detected",
            "2026-06-05 08:34:10, INFO, 192.168.1.101, User admin logged in"
        ]
        print("\n[Hệ thống]: Không có log được nhập. Đã nạp 6 dòng log mẫu mặc định.")
    
    return raw_list


def clean_logs(raw_list):
    cleaned = []
    for log in raw_list:
        log = log.strip()
        if not log:
            continue
        
        parts = log.split(",")
        if len(parts) >= 4:
            timestamp = parts[0].strip()
            level = parts[1].strip().upper()
            ip = parts[2].strip()
            message = ",".join(parts[3:]).strip()
            
            cleaned.append([timestamp, level, ip, message])
            
    print(f"\n[Thành công]: Đã làm sạch dữ liệu. Lưu giữ {len(cleaned)} dòng log hợp lệ.")
    return cleaned


def display_logs(log_list, title="DANH SÁCH LOG"):
    print(f"\n--- {title} ---")
    if not log_list:
        print("Không có dữ liệu log.")
        return
    
   
    print(f"{'Thời gian':<20} | {'Mức độ':<8} | {'Địa chỉ IP':<15} | Thông điệp")
    print("-" * 75)
    for log in log_list:
        timestamp, level, ip, message = log
        print(f"{timestamp:<20} | {level:<8} | {ip:<15} | {message}")
    print("-" * 75)


def filter_high_severity(log_list):
    high_severity_logs = []
    for log in log_list:
        level = log[1]
        if level in ["ERROR", "CRITICAL"]:
            high_severity_logs.append(log)
            
    display_logs(high_severity_logs, "DANH SÁCH LOG CẢNH BÁO MỨC ĐỘ CAO (ERROR/CRITICAL)")


def mask_ip(ip_str):
    parts = ip_str.split(".")
    if len(parts) == 4:
        return f"{parts[0]}.{parts[1]}.{parts[2]}.xxx"
    return "xxx.xxx.xxx.xxx"


def mask_logs(log_list):
    masked_list = []
    for log in log_list:
        timestamp, level, ip, message = log
        masked_ip_addr = mask_ip(ip)
        masked_list.append([timestamp, level, masked_ip_addr, message])
        
    display_logs(masked_list, "DANH SÁCH LOG ĐÃ MÃ HÓA IP (MASKING)")


def menu():
    raw_logs = []
    cleaned_logs = []
    import time
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        match choice:
            case "1":
                raw_logs = input_raw_logs()
                cleaned_logs = clean_logs(raw_logs)
                display_logs(cleaned_logs, "DỮ LIỆU LOG SAU KHI LÀM SẠCH")
            case "2":
                if not cleaned_logs:
                    print("\n[Lỗi]: Vui lòng chọn chức năng 1 để nhập và làm sạch log trước!")
                else:
                    filter_high_severity(cleaned_logs)
            case "3":
                if not cleaned_logs:
                    print("\n[Lỗi]: Vui lòng chọn chức năng 1 để nhập và làm sạch log trước!")
                else:
                    mask_logs(cleaned_logs)
            case "4":
                print("\nĐã đóng hệ thống. Tạm biệt!")
                break
            case _:
                print("\nLựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 4.")
if __name__ == "__main__":
              time.sleep(3)
    menu()
