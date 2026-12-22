# Mô phỏng tác động token của đợt sửa đổi này

`token_simulation.py` ước lượng — **không đo thật** — mức token tiết kiệm được từ các quy tắc vừa thêm vào quy trình (test theo scope, thứ tự prompt cố định để cache, giới hạn độ dài SRS/SAD, ngân sách tạm thời). Coi nó cùng mức độ tin cậy với đề xuất "đường nhanh" ở mục 4.11 của sách: suy ra từ một lần thực nghiệm thật (Phụ lục H) cộng các giả định tường minh, **chưa phải một lần kiểm chứng thứ hai**.

## Chạy

```bash
python3 token_simulation.py                    # mặc định: 20 việc mức 0, 8 mức 1, 3 mức 2
python3 token_simulation.py --items 40,15,5     # tùy chỉnh số việc theo mức
```

Không cần cài thêm gì (chỉ dùng thư viện chuẩn của Python 3).

## Giả định chính (sửa trực tiếp trong file khi có số liệu thật)

1. **Mốc trước khi sửa (baseline)**: Phụ lục H chỉ đo được MỘT con số gộp (1,737 nghìn token cho 1 việc mức 2 + 1 việc mức 1 + 1 việc mức 0 làm chung bởi cả đội), không tách theo mức. Script chia con số đó theo tỷ trọng 8% / 20% / 72% cho mức 0/1/2 — đây là suy đoán hợp lý dựa trên độ dày tài liệu mỗi mức, không phải số đo.
2. **Mỗi quy tắc mới** được gán: (a) quy tắc đó động vào bao nhiêu % tổng token của một việc, và (b) quy tắc giảm được bao nhiêu % trong phần đó. Xem các hằng số `RULES` trong file.
3. Ngân sách tạm thời + tự kiểm token trước handoff (mục 4.11) **không được mô hình hóa trực tiếp** vì nó chủ yếu cắt các ca lệch chuẩn (runaway), không phải trung vị — mô hình tính theo trung bình nên không thấy hiệu ứng này; thực tế hiệu quả có thể cao hơn số script in ra, ở việc bất thường.

## Kết quả mặc định (31 việc: 20/8/3)

```
Before: 9,310k tokens
After:  6,825k tokens
Saved:  2,485k tokens (~27%)
```

## Cách dùng số này đúng cách

- **Đừng trích dẫn 27% như một con số đã kiểm chứng** trong báo cáo ra ngoài — nó là ước lượng nội bộ để quyết định có đáng áp dụng quy tắc hay không.
- Khi dự án thật đã chạy ~10 việc/mức (theo "Measure and set budgets", mục 4.11), thay `BASELINE_PER_ITEM` và tỷ trọng `share_of_tokens` bằng số đo thật (cột "Token" trong backlog, A22), chạy lại để có số đáng tin hơn.
- Nếu số thật lệch nhiều so với giả định ở đây, đó chính là tín hiệu nên điều chỉnh ngưỡng/quy tắc ở retro (mục 4.11 đã có bước này).
