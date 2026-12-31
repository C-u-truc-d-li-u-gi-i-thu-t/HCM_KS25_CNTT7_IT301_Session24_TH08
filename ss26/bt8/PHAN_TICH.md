# Phân tích và thiết kế: thời lượng xem phổ biến nhất VieON

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Bẫy và lỗi được xử lý |
|---|---|---|---|
| 1. Xem lượt xem | Không nhập thêm; dùng danh sách hiện tại | In các số phút và Có <n> lượt xem | Danh sách rỗng in Có 0 lượt xem |
| 2. Chọn giải pháp | Chuỗi 1, 2 hoặc 3 | Chọn giải pháp 1, giải pháp 2 hoặc bản nháp; in tên đang dùng | Giá trị khác in Lỗi: Giải pháp phải là 1, 2 hoặc 3; vẫn quay lại menu |
| 3. Tìm phổ biến nhất | Không nhập thêm; dùng giải pháp đang chọn | In mức có nhiều lượt nhất, số lượt và tên giải pháp | Rỗng in Chưa có lượt xem nào; nếu hòa thì lấy mức nhỏ nhất; mức có số lượt lớn hơn thắng mức nhỏ hơn |
| 4. Thêm lượt xem | Số nguyên phút từ 1 đến 45 | Thêm vào cuối danh sách, in số thứ tự và số phút | Sai định dạng hoặc ngoài khoảng in Lỗi: Số phút phải là số nguyên từ 1 đến 45; không thêm dữ liệu |
| 5. Kiểm chứng tính chất | Hạt giống 0–9999, số bộ 1–5000 | Báo số bộ đạt hoặc số bộ vi phạm và bộ sai đầu tiên | Sai hạt giống in `Lỗi: Hạt giống phải là số nguyên từ 0 đến 9999`; sai số bộ in `Lỗi: Số bộ phải là số nguyên từ 1 đến 5000`. Cùng hạt giống sinh cùng bộ dữ liệu; hàm được kiểm tra nhận bản sao để tránh sửa bộ gốc |
| 6. Đo | Không nhập thêm | In thời gian hai giải pháp với n = 500, 1000, 2000 | Dữ liệu có 45 mức khác nhau; thời gian thay đổi theo máy và phiên chạy |
| 7. Thoát | Không nhập thêm | In Tạm biệt! rồi kết thúc | Lựa chọn menu ngoài 1–7 in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7. rồi tiếp tục |

Dữ liệu mẫu ban đầu là [45, 12, 45, 3, 12, 30, 12, 45, 3, 44]. Mức 12 và 45 cùng xuất hiện 3 lần nên chức năng 3 trả 12. Với [45, 45, 3], mức 45 xuất hiện nhiều hơn nên trả 45. Danh sách rỗng có kết quả None trong hàm nghiệp vụ.

## 2. Luồng chương trình

1. Tạo danh sách mẫu và chọn giải pháp 2 làm giải pháp hiện hành.
2. In menu, đọc lựa chọn và chạy chức năng tương ứng.
3. Với dữ liệu nhập, kiểm tra trước khi cập nhật hoặc chạy kiểm chứng. Nếu sai, in Lỗi: <thông báo> và quay lại menu.
4. Chức năng tìm kiếm gọi giải pháp đang chọn; chức năng kiểm chứng tạo dữ liệu bằng bộ sinh ngẫu nhiên cục bộ theo hạt giống.
5. Chức năng đo gọi benchmark; chức năng thoát in lời chào tạm biệt và dừng vòng lặp.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

Với dữ liệu mẫu, bảng tần suất là:

| Số phút | 3 | 12 | 30 | 44 | 45 |
|---|---:|---:|---:|---:|---:|
| Số lượt | 2 | 3 | 1 | 1 | 3 |

**Giải pháp 1 — đếm vét cạn.** Với từng giá trị trong danh sách, gọi count để đếm lại số lần xuất hiện. Cập nhật đáp án nếu số đếm lớn hơn đáp án hiện tại; nếu hòa thì giữ giá trị nhỏ hơn. Vì vậy 12 thắng 45 ở dữ liệu mẫu.

Mã giả:

    nếu danh sách rỗng: trả None
    best = chưa có; best_count = 0
    với mỗi value trong danh sách:
        count = số lần value xuất hiện trong toàn danh sách
        nếu count lớn hơn best_count, hoặc hòa và value nhỏ hơn best:
            lưu value và count
    trả best

**Giải pháp 2 — từ điển.** Duyệt danh sách một lần để tăng bộ đếm của từng mức. Duyệt các cặp mức và số đếm để chọn số đếm lớn nhất, hòa thì chọn mức nhỏ hơn. Cách này không sắp xếp và không gọi count.

Mã giả:

    nếu danh sách rỗng: trả None
    counts = từ điển rỗng
    với mỗi value trong danh sách: tăng counts[value]
    best = chưa có; best_count = 0
    với mỗi (value, count) trong counts:
        cập nhật best theo số đếm lớn nhất, hòa thì lấy value nhỏ hơn
    trả best

## 4. Bốn tính chất và lời giải sai bị bắt

| Tính chất | Lời giải sai bị bắt | Bộ dữ liệu làm lộ |
|---|---|---|
| Rỗng phải trả None | Luôn trả 0 khi danh sách rỗng | [] cho đáp án 0 |
| Đáp án phải có trong dữ liệu | Luôn trả 0 | [1, 2] cho đáp án 0 |
| Đáp án phải có số lượt lớn nhất | Trả phần tử đầu tiên | [2, 1, 1] cho đáp án 2 |
| Hòa thì lấy mức nhỏ nhất | Trả mức lớn nhất | [1, 2] cho đáp án 2 |

violations kiểm tra theo đúng thứ tự này và dừng ngay ở hai lỗi đầu: danh sách rỗng trả sai, hoặc đáp án không có trong dữ liệu.

## 5. Kiểm chứng bản nháp

| Hạt giống | Số bộ | Kết quả | Nguyên nhân |
|---:|---:|---|---|
| 7 | 300 | Vi phạm ở 46 bộ; bộ đầu tiên [1, 2, 3]: chưa phải nhỏ nhất trong các mức hòa | Bản nháp dùng >=, nên khi tần suất hòa sẽ thay đáp án bằng mức gặp sau cùng; trả 3 thay vì 1. |
| 8 | 300 | Vi phạm ở 43 bộ; bộ đầu tiên [1, 1, 4, 4]: chưa phải nhỏ nhất trong các mức hòa | 1 và 4 cùng có 2 lượt; bản nháp trả mức gặp sau cùng là 4 thay vì 1. |

## 6. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n²); 500: 2.36 ms, 1000: 9.29 ms, 2000: 39.08 ms | O(n + k), với k là số mức khác nhau; 500: 0.04 ms, 1000: 0.07 ms, 2000: 0.15 ms |
| Bộ nhớ phụ | O(1) | O(k) để lưu bộ đếm |
| Độ dễ đọc | Ngắn, gần với cách đếm thủ công | Cần hiểu từ điển, nhưng tách rõ bước đếm và bước chọn |
| Dễ bảo trì | Quy tắc hòa nằm trong điều kiện cập nhật; thay đổi dữ liệu vẫn đơn giản | Bộ đếm tập trung theo mức; tiện mở rộng thêm thống kê |
| Phù hợp bối cảnh | Dễ minh họa cho danh sách nhỏ, nhưng chậm khi dữ liệu tăng | Phù hợp dữ liệu lượt xem lớn và yêu cầu xử lý nhanh |

Khi n tăng gấp đôi, thời gian đo của giải pháp 1 tăng khoảng 3.94 lần (500→1000) và 4.21 lần (1000→2000), gần xu hướng bậc hai. Giải pháp 2 tăng khoảng 1.86 và 2.03 lần, gần tuyến tính khi số mức khác nhau bị giới hạn ở 45.

Phiên bản Python và máy đo: Python 3.12.4 trên Windows; mỗi số là lần nhanh nhất trong 3 lượt timeit.

## 7. Lựa chọn

Chọn giải pháp 2 cho chương trình vì kết quả vẫn tuân theo quy tắc hòa, không sửa danh sách, không sắp xếp và chạy nhanh hơn rõ rệt trên các cỡ dữ liệu đã đo. Giải pháp 1 được giữ lại làm cách đối chiếu dễ hiểu và minh họa chi phí của việc đếm lại toàn danh sách.
