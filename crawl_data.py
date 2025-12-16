import requests
import json
import csv
import time

BASE_URL = "https://transfermarkt-api.fly.dev"
COMPETITION_ID = "GB1" # Giải Ngoại hạng Anh
OUTPUT_FILE = "football/players_dataset.csv"
TARGET_COUNT = 550 

def get_json(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Lỗi khi tải {url}: {e}")
        return None

def crawl():
    # Lấy danh sách CLB
    print(f"Đang lấy danh sách CLB cho giải đấu: {COMPETITION_ID}...")
    clubs_data = get_json(f"{BASE_URL}/competitions/{COMPETITION_ID}/clubs")
    
    if not clubs_data or 'clubs' not in clubs_data:
        print("Không lấy được danh sách CLB.")
        return

    clubs = clubs_data['clubs']
    print(f"Tìm thấy {len(clubs)} CLB.")

    all_players = []
    
    # Duyệt qua các CLB
    for club in clubs:
        if len(all_players) >= TARGET_COUNT:
            break
            
        club_id = club['id']
        club_name = club['name']
        print(f"Đang thu thập cầu thủ từ {club_name} (ID: {club_id})...")
        
        players_data = get_json(f"{BASE_URL}/clubs/{club_id}/players")
        if not players_data or 'players' not in players_data:
            continue
            
        players = players_data['players']
        
        for p in players:
            # Trích xuất thông tin cơ bản
            name = p.get('name', '')
            age = p.get('age', '')
            height = p.get('height', '')
            position = p.get('position', '')
            foot = p.get('foot', '')
            joined_on = p.get('joinedOn', '')
            signed_from = p.get('signedFrom', '')
            market_value = p.get('marketValue', '')
            
            # Trích xuất quốc tịch (lấy cái đầu tiên)
            nationality = p.get('nationality', [])
            nat_str = nationality[0] if nationality and isinstance(nationality, list) else ''
            
            # Lọc bỏ các dòng không có Giá trị thị trường (vì đây là mục tiêu của chúng ta)
            if not market_value:
                continue

            row = {
                'name': name,
                'age': age,
                'height': height,
                'nationality': nat_str,
                'position': position,
                'foot': foot,
                'club': club_name,
                'joined_on': joined_on,
                'signed_from': signed_from,
                'market_value': market_value
            }
            all_players.append(row)
        
        print(f"Đã thu thập được {len(all_players)} cầu thủ.")
        time.sleep(1) # Be polite to API

    # 3. Lưu vào file CSV
    print(f"Đang lưu {len(all_players)} cầu thủ vào {OUTPUT_FILE}...")
    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
        fieldnames = ['name', 'age', 'height', 'nationality', 'position', 'foot', 'club', 'joined_on', 'signed_from', 'market_value']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_players)
        
    print("Hoàn tất!")

if __name__ == "__main__":
    crawl()
