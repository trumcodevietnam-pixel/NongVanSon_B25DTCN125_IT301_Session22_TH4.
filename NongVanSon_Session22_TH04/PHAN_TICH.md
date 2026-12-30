# Phân tích và thiết kế: cước taxi Vinasun

## 1. Input / Output

| Chức năng | Input | Output hợp lệ | Bẫy |
|---|---|---|---|
| 1 | Loại xe hiện tại | Bảng cước | Không cần nhập thêm |
| 2 | Chuỗi 4 hoặc 7 | Đang tính cho xe 4/7 chỗ | Lỗi: Loại xe phải là 4 hoặc 7; giữ xe cũ |
| 3 | Chuỗi km | km, bậc, cước | 0, 1000, 12.55, 1,5, 5., chữ: Lỗi: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân |
| 4 | Chuỗi chuyến cách nhau bằng ; | Từng chuyến và tổng | Bỏ phần rỗng; nếu rỗng hết: Lỗi: Chưa nhập chuyến nào; nếu sai: Lỗi: Chuyến thứ k: <lỗi>; không in kết quả một phần |
| 5 | 5 | Tạm biệt! | Kết thúc |
| Menu sai | Giá trị khác 1–5 | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. | Quay lại menu |

## 2. Luồng chương trình và menu phụ

Khởi tạo xe 4 chỗ. Lặp: in menu, đọc lựa chọn, gọi hàm tương ứng. Khi chọn xe, kiểm tra trước khi gán. Khi tính một chuyến, đọc km, xác định bậc, tính tiền rồi in. Khi tính nhiều chuyến, kiểm tra và tính toàn bộ vào list trước khi in. Bắt ValueError, in Lỗi: và quay lại menu. Chọn 5 thì thoát.

## 3. bisect_left hay bisect_right: bảng bậc

LIMITS = [10, 100, 300]. Bậc hiển thị bằng chỉ số bisect + 1.

| km | tenths | bisect_left (bậc) | bisect_right (bậc) |
|---|---:|---:|---:|
| 1 | 10 | 0 (1) | 1 (2) |
| 1.1 | 11 | 1 (2) | 1 (2) |
| 10 | 100 | 1 (2) | 2 (3) |
| 10.1 | 101 | 2 (3) | 2 (3) |
| 30 | 300 | 2 (3) | 3 (4) |
| 30.1 | 301 | 3 (4) | 3 (4) |

Chọn bisect_left vì ngưỡng thuộc bậc dưới. tier_of không dùng if hoặc vòng lặp.

## 4. Cước lũy tiến: giải thuật, chạy tay 12.5 km

Duyệt các ngưỡng tăng dần. Mỗi bậc lấy min(quãng đường, ngưỡng trên) trừ ngưỡng dưới nếu còn quãng đường. Nhân đơn giá rồi chia 10. Phần vượt ngưỡng cuối tính theo đơn giá cuối.

Xe 4 chỗ, 125 đơn vị:
- Bậc 1: 10 × 12000 / 10 = 12.000đ.
- Bậc 2: 90 × 15800 / 10 = 142.200đ.
- Bậc 3: 25 × 13600 / 10 = 34.000đ.
- Tổng: 188.200đ.

10 km = 154.200đ; 10.1 km = 155.560đ. Không nhân toàn bộ quãng đường với giá bậc cuối. Lưu số nguyên theo 0,1 km để tránh sai số biểu diễn float; các đơn giá hiện tại chia hết cho 10 nên phép chia nguyên cho kết quả chính xác.

## 5. Thêm bậc mới; Big-O

Thêm ngưỡng vào LIMITS đúng thứ tự tăng dần và cập nhật RATES của cả hai loại xe, đảm bảo số giá bằng số ngưỡng cộng một. Không sửa chuỗi if/elif hay thuật toán tra bậc. Với m ngưỡng, tra bậc O(log m), bộ nhớ phụ O(1). Tính cước O(m); n chuyến O(nm) và O(n) bộ nhớ kết quả. Với bảng cước cố định, thời gian tuyến tính theo số chuyến. Kiểm thử 100.000 chuyến bằng kiem_tra.py, giới hạn 2 giây; thời gian thực tế phụ thuộc máy.
