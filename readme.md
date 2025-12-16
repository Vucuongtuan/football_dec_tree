# Dự Đoán Giá Trị Cầu Thủ Bóng Đá

Dự án này thu thập dữ liệu từ Transfermarkt thông qua một API công khai từ 1 bên thứ 3 https://github.com/felipeall/transfermarkt-api, làm sạch dữ liệu và xây dựng mô hình Cây Quyết Định (Decision Tree) để dự đoán phân khúc giá trị thị trường của các cầu thủ.

## Các tệp tin:

- `crawl_data.py`: Script để lấy dữ liệu từ API và lưu vào `players_dataset.csv`.
- `inspect_api.py`: Script hỗ trợ để khám phá các endpoint của API.
- `player_value_prediction.ipynb`: Jupyter Notebook dùng cho phân tích khám phá dữ liệu (EDA), tiền xử lý và huấn luyện mô hình.
- `players_dataset.csv`: Tập dữ liệu thô (được tạo bởi script thu thập dữ liệu).
- `api_list.md`: Danh sách các endpoint API đã sử dụng.

## Cài đặt & Chạy:

1. **Cài đặt các thư viện:**

   ```bash
   pip install requests pandas scikit-learn matplotlib seaborn
   ```

2. **Thu thập dữ liệu (tùy chọn nếu đã có file csv):**

   ```bash
   python crawl_data.py
   ```

3. **Chạy phân tích:**
   Mở `player_value_prediction.ipynb` trong VS Code hoặc Jupyter và chạy tất cả các cell.
