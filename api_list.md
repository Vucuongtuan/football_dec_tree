## API Giải đấu

GET /competitions/search/{competition_name}
→ Tìm kiếm giải đấu theo tên

GET /competitions/{competition_id}/clubs
→ Lấy danh sách CLB thuộc giải đấu

## API Câu lạc bộ

GET /clubs/search/{club_name}
→ Tìm kiếm CLB theo tên

GET /clubs/{club_id}/profile
→ Lấy thông tin chi tiết CLB

GET /clubs/{club_id}/players
→ Lấy danh sách cầu thủ của CLB

## API Cầu thủ

GET /players/search/{player_name}
→ Tìm kiếm cầu thủ theo tên

GET /players/{player_id}/profile
→ Lấy hồ sơ cầu thủ

GET /players/{player_id}/market_value
→ Lấy giá trị chuyển nhượng cầu thủ

GET /players/{player_id}/transfers
→ Lịch sử chuyển nhượng cầu thủ

GET /players/{player_id}/jersey_numbers
→ Số áo cầu thủ qua các CLB

GET /players/{player_id}/stats
→ Thống kê thi đấu cầu thủ

GET /players/{player_id}/injuries
→ Lịch sử chấn thương cầu thủ

GET /players/{player_id}/achievements
→ Thành tích & danh hiệu cầu thủ
