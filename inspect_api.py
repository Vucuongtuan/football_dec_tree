import requests
import json

BASE_URL = "https://transfermarkt-api.fly.dev"

def get_json(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Lỗi khi tải {url}: {e}")
        return None

print("--- 1. Đang tìm kiếm Giải Ngoại hạng Anh ---")
search_data = get_json(f"{BASE_URL}/competitions/search/premier%20league")
if not search_data or 'results' not in search_data or not search_data['results']:
    print("Không tìm thấy giải đấu.")
    exit()

comp_id = search_data['results'][0]['id']
comp_name = search_data['results'][0]['name']
print(f"Đã tìm thấy Giải đấu: {comp_name} (ID: {comp_id})")

print("\n--- 2. Đang lấy danh sách CLB từ Giải đấu ---")
clubs_data = get_json(f"{BASE_URL}/competitions/{comp_id}/clubs")
if not clubs_data or 'clubs' not in clubs_data or not clubs_data['clubs']:
    print("Không tìm thấy CLB.")
    exit()

first_club = clubs_data['clubs'][0]
club_id = first_club['id']
club_name = first_club['name']
print(f"Đã tìm thấy CLB: {club_name} (ID: {club_id})")

print("\n--- 3. Đang lấy danh sách Cầu thủ từ CLB ---")
players_data = get_json(f"{BASE_URL}/clubs/{club_id}/players")
if not players_data or 'players' not in players_data or not players_data['players']:
    print("Không tìm thấy cầu thủ.")
    exit()

first_player = players_data['players'][0]
print("Dữ liệu cầu thủ mẫu (từ Danh sách):")
print(json.dumps(first_player, indent=2))

player_id = first_player['id']
print(f"\n--- 4. Đang lấy Hồ sơ Cầu thủ (ID: {player_id}) ---")
profile_data = get_json(f"{BASE_URL}/players/{player_id}/profile")
print("Hồ sơ cầu thủ mẫu (Chi tiết):")
print(json.dumps(profile_data, indent=2))

print(f"\n--- 5. Đang lấy Thống kê Cầu thủ (ID: {player_id}) ---")
stats_data = get_json(f"{BASE_URL}/players/{player_id}/stats")
print("Thống kê cầu thủ mẫu:")
print(json.dumps(stats_data, indent=2))
