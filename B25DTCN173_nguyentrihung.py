import json
import os

DATA_FILE = 'data.json'
players = []

def calc_score(ban_thang, kien_tao):
    return (ban_thang * 2) + kien_tao

def calc_title(score):
    if score > 40:
        return "vàng"
    elif score > 20:
        return "bạc"
    else:
        return "đồng"

def input_stat(prompt):
    while True:
        try:
            val = int(input(prompt))
            if val >= 0:
                return val
            print("giá trị phải lớn hơn hoặc bằng 0")
        except ValueError:
            print("vui lòng nhập một số nguyên hợp lệ")

def display_table(player_list):
    if not player_list:
        print("\ndanh sách trống")
        return
    

    print(f"{'mã ct':<10} | {'tên cầu thủ':<20} | {'số trận':<8} | {'bàn thắng':<10} | {'kiến tạo':<9} | {'điểm tt':<8} | {'danh hiệu':<10}")
    for ct in player_list:
        print(f"{ct['ma_ct']:<10} | {ct['ten_ct']:<20} | {ct['so_tran']:<8} | {ct['ban_thang']:<10} | {ct['kien_tao']:<9} | {ct['diem_thanh_tich']:<8} | {ct['danh_hieu']:<10}")

def load_data():
    global players
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as file:
                players = json.load(file)
            print(f"đã nạp thành công {len(players)} cầu thủ từ {DATA_FILE}")
        except Exception as e:
            print(f"không thể đọc file {e}")
            players = []
    else:
        print(f"file {DATA_FILE} chưa tồn tại bắt đầu với danh sách trống")
        players = []

def save_data():
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as file:
            json.dump(players, file, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f"không thể lưu file {e}")

def menu_1_display():
    load_data()
    display_table(players)

def menu_2_add():
    print("\nthêm mới cầu thủ")
    ma_ct = input("nhập mã ct: ").strip()
    
    if any(ct['ma_ct'] == ma_ct for ct in players):
        print("mã ct đã tồn tại")
        return

    ten = input("nhập tên ct: ").strip()
    so_tran = input_stat("nhập số trận: ")
    ban_thang = input_stat("nhập bàn thắng: ")
    kien_tao = input_stat("nhập kiến tạo: ")
    
    score = calc_score(ban_thang, kien_tao)
    title = calc_title(score)
    
    new_ct = {
        "ma_ct": ma_ct,
        "ten_ct": ten,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem_thanh_tich": score,
        "danh_hieu": title
    }
    
    players.append(new_ct)
    print("đã thêm cầu thủ thành công")

def menu_3_update():
    print("\ncập nhật thông tin cầu thủ")
    ma_ct = input("nhập mã ct cần cập nhật: ").strip()
    
    for ct in players:
        if ct['ma_ct'] == ma_ct:
            print(f"đang cập nhật cho cầu thủ: {ct['ten_ct']}")
            ct['ban_thang'] = input_stat("nhập bàn thắng mới: ")
            ct['kien_tao'] = input_stat("nhập kiến tạo mới: ")
            
            ct['diem_thanh_tich'] = calc_score(ct['ban_thang'], ct['kien_tao'])
            ct['danh_hieu'] = calc_title(ct['diem_thanh_tich'])
            
            print("cập nhật thành công")
            return
            
    print("không tìm thấy mã ct này")

def menu_4_delete():
    print("\nxoá cầu thủ")
    ma_ct = input("nhập mã ct cần xoá: ").strip()
    
    for i, ct in enumerate(players):
        if ct['ma_ct'] == ma_ct:
            confirm = input(f"bạn có chắc muốn xóa cầu thủ '{ct['ten_ct']}'? (y/n): ").strip().lower()
            if confirm == 'y':
                del players[i]
                print("đã xoá cầu thủ")
            else:
                print("đã hủy thao tác xoá")
            return
            
    print("không tìm thấy mã ct này")

def menu_5_search():
    print("\ntìm kiếm cầu thủ")
    keyword = input("nhập mã ct hoặc tên cần tìm: ").strip().lower()
    
    results = [ct for ct in players if keyword in ct['ma_ct'].lower() or keyword in ct['ten_ct'].lower()]
    
    if results:
        print(f"\ntìm thấy {len(results)} kết quả:")
        display_table(results)
    else:
        print("không tìm thấy cầu thủ nào phù hợp")

def menu_6_sort():
    print("\nsắp xếp danh sách")
    print("1 theo điểm thành tích giảm dần")
    print("2 theo bàn thắng giảm dần")
    choice = input("chọn cách sắp xếp (1/2): ").strip()
    
    if choice == '1':
        players.sort(key=lambda x: x['diem_thanh_tich'], reverse=True)
        print("đã sắp xếp theo điểm thành tích giảm dần")
    elif choice == '2':
        players.sort(key=lambda x: x['ban_thang'], reverse=True)
        print("đã sắp xếp theo bàn thắng giảm dần")
    else:
        print("lựa chọn không hợp lệ")
    
    display_table(players)

def menu_7_stats_players():
    print("\n--- thống kê cầu thủ theo danh hiệu ---")
    for title in ["vàng", "bạc", "đồng"]:
        print(f"\n* danh hiệu {title}:")
        group = [ct for ct in players if ct['danh_hieu'] == title]
        if group:
            for ct in group:
                print(f"  - {ct['ma_ct']} - {ct['ten_ct']}")
        else:
            print("  không có cầu thủ nào")

def menu_8_stats_count():
    print("\nthống kê số lượng cầu thủ theo danh hiệu")
    stats = {"vàng": 0, "bạc": 0, "đồng": 0}
    
    for ct in players:
        stats[ct['danh_hieu']] += 1
        
    for title, count in stats.items():
        print(f"- {title}: {count} cầu thủ")

def menu_9_min_max():
    if not players:
        print("danh sách trống")
        return
        
    max_score = max(ct['diem_thanh_tich'] for ct in players)
    min_score = min(ct['diem_thanh_tich'] for ct in players)
    
    print("\ndanh sách cầu thủ có điểm thành tích cao nhất")
    highest_players = [ct for ct in players if ct['diem_thanh_tich'] == max_score]
    display_table(highest_players)
    
    print("\ndanh sách cầu thủ có điểm thành tích thấp nhất")
    lowest_players = [ct for ct in players if ct['diem_thanh_tich'] == min_score]
    display_table(lowest_players)

def main():
    load_data()
    
    while True:
        choice = input("""1. Hiển thị danh sách cầu thủ
2. Thêm mới cầu thủ
3. Cập nhật thông tin cầu thủ
4. Xóa cầu thủ
6. Tìm kiếm cầu thủ
6. Sắp xếp danh sách cầu thủ
7. Thống kê cầu thủ theo danh hiệu
8. Thống kê số lượng cầu thủ theo danh hiệu
9. Hiển thị danh sách cầu thủ có nhiều danh hiệu và ít danh hiệu nhất
10. Thoát
Chọn: """).strip()
        
        match choice:
            case '1': 
                menu_1_display()
            case '2': 
                menu_2_add()
            case '3': 
                menu_3_update()
            case '4': 
                menu_4_delete()
            case '5': 
                menu_5_search()
            case '6': 
                menu_6_sort()
            case '7': 
                menu_7_stats_players()
            case '8': 
                menu_8_stats_count()
            case '9': 
                menu_9_min_max()
            case '10':
                save_data()
                print("dữ liệu đã được lưu tạm biệt")
                break
            case _:
                print("lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 10")

if __name__ == "__main__":
    main()