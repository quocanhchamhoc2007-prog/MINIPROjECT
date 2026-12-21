# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION
## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai `LinkedQueue`: hàng ưu tiên và hàng thường | `enqueue`: O(1), `dequeue`: O(1), duyệt hàng: O(n) | Đảm bảo nguyên tắc FIFO, xe đến trước được phục vụ trước trong từng hàng. Thêm và lấy xe ở hai đầu hàng đợi không cần dịch chuyển phần tử. | List Python: loại vì `pop(0)` có độ phức tạp O(n), phải dịch chuyển các phần tử còn lại. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` kết hợp biến đếm số xe ưu tiên liên tiếp | Lấy xe khỏi đầu hàng: O(1); kiểm tra điều kiện ưu tiên: O(1) | Đáp ứng quy tắc ưu tiên xe ưu tiên, nhưng sau 3 xe ưu tiên liên tiếp nếu có xe thường đang chờ thì phải gọi một xe thường. | Một hàng đợi duy nhất: khó tách hai nhóm và thực hiện quy tắc ưu tiên. Sắp xếp danh sách: không cần thiết và có thể làm thay đổi thứ tự FIFO. |
| Xe rời hàng chờ (FR-07) | `LinkedQueue` và duyệt các Node | Tìm xe: O(n); xóa Node tìm được: O(1); tổng thể: O(n) | Có thể tìm xe theo biển số và loại bỏ đúng Node mà không cần chuyển toàn bộ dữ liệu sang cấu trúc khác. | Chỉ dùng `dequeue`: không phù hợp vì chỉ xóa được xe ở đầu hàng, trong khi yêu cầu cho phép xe bất kỳ rời hàng. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | List lưu lịch sạc, hai `LinkedStack` lưu lịch sử thao tác và thao tác làm lại | Thêm/xóa lịch trong list: O(n) trong trường hợp xấu nhất; `push`/`pop` Stack: O(1) | List thuận tiện để truy cập và quản lý lịch theo vị trí. Stack phù hợp với Hoàn tác/Làm lại theo nguyên tắc LIFO: thao tác gần nhất được xử lý trước. | Queue: loại vì FIFO không phù hợp với Hoàn tác/Làm lại. Chỉ dùng một Stack: không quản lý độc lập được lịch sử hoàn tác và làm lại. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | Thêm xe mới: O(1); lấy danh sách: O(1) nếu chỉ duyệt tối đa 5 phần tử | Tự động giữ tối đa 5 xe gần nhất; khi thêm xe thứ 6, phần tử cũ nhất tự bị loại bỏ. | List không giới hạn: phải tự kiểm tra và xóa phần tử cũ, dễ vượt quá giới hạn 5 xe. |
| Tính tiền theo bậc (FR-08) | Đệ quy kết hợp bảng giá các bậc | O(k), với k là số bậc giá được xử lý | Mỗi lần gọi đệ quy xử lý một bậc giá, phần kWh còn lại được chuyển sang bậc tiếp theo. Cách này thể hiện rõ yêu cầu tính tiền theo từng bậc. | Tính một đơn giá cho toàn bộ kWh: sai nghiệp vụ vì mỗi bậc có đơn giá khác nhau. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| `LinkedQueue.enqueue` | O(1) | Tạo Node mới và nối vào `tail`, không cần duyệt các Node khác. |
| `LinkedQueue.dequeue` | O(1) | Lấy Node ở `head`, cập nhật `head` sang Node kế tiếp. |
| `LinkedQueue.roi_hang` | O(n) | Phải duyệt tối đa n Node để tìm xe có biển số cần xóa. |
| `LichSac.huy_lich` | O(n) | Phải tìm lịch theo biển số trong danh sách trước khi xóa lịch đó. |
| `LichSac.hoan_tac` (thao tác huỷ) | O(n) | Phải tìm lại vị trí và chèn lịch đã hủy vào danh sách; thao tác lấy lịch sử từ Stack là O(1). |
| `TramSac.xe_den` | O(n) | Phải kiểm tra biển số trùng trong hàng chờ trước khi thêm xe vào hàng tương ứng. |
| `TramSac.goi_xe` | O(1) | Chỉ kiểm tra quy tắc ưu tiên, lấy xe ở đầu một hàng và cập nhật danh sách 5 xe gần nhất. |

**Lưu ý:** Các độ phức tạp trên tính theo cách triển khai đã mô tả. Nếu mã nguồn thực tế có thêm thao tác duyệt danh sách hoặc chuyển đổi cấu trúc dữ liệu thì cần tính lại theo thao tác đó.

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
Dán nguyên bảng kết quả in ra từ chức năng 10 tại đây.

Không tự điền số liệu ước lượng hoặc số liệu của máy khác.
```

**Nhận xét:**

Khi n tăng gấp đôi, cần so sánh thời gian thực tế của từng cột giữa hai lần đo liên tiếp. Nếu thời gian tăng xấp xỉ 2 lần, thuật toán có xu hướng tuyến tính O(n); nếu tăng xấp xỉ 4 lần, có thể có xu hướng O(n²). Đối với thao tác thêm và lấy phần tử ở đầu/cuối hàng đợi liên kết, thời gian lý thuyết là O(1), không tăng tuyến tính theo số phần tử. Vì vậy, `LinkedQueue` phù hợp để quản lý hàng xe chờ của VoltGo, đặc biệt khi số lượng xe tăng lên.

## 4. Phân tích mã do AI sinh (`ai_thong_ke.py`)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| `ai_tong_kwh` | Cần đối chiếu mã nguồn và kiểm thử trước khi kết luận. Đúng nếu tính tổng kWh của tất cả phiên theo yêu cầu; cần sửa nếu bỏ sót phiên hoặc xử lý sai danh sách rỗng. | O(n) nếu duyệt mỗi phiên đúng một lần. | Với n phiên sạc, hàm cần kiểm tra từng phiên để cộng lượng kWh. Cần thử danh sách rỗng, phiên có kWh bằng 0 và nhiều phiên liên tiếp. |
| `ai_bo_phien_xong` | Cần đối chiếu mã nguồn và kiểm thử trước khi kết luận. Đúng nếu chỉ loại các phiên đã hoàn tất, giữ nguyên các phiên chưa hoàn tất. | O(n) nếu duyệt một lần để lọc các phiên. | Cần kiểm tra trường hợp không có phiên hoàn tất, tất cả phiên đều hoàn tất và danh sách có cả phiên đang chờ, đang sạc và đã xong. |
| `ai_dem_luot` | Cần đối chiếu điều kiện đếm trong SRS và mã nguồn trước khi kết luận. | O(n) nếu duyệt từng phiên một lần. | Cần xác định chính xác thế nào là một lượt hợp lệ, tránh đếm trùng hoặc tính cả phiên không thỏa điều kiện nghiệp vụ. |

**Kết luận phần AI:** Không nên giữ hoặc loại bỏ một hàm chỉ dựa trên tên hàm. Cần chạy thử với dữ liệu đầu vào có kết quả mong đợi, so sánh kết quả thực tế với kết quả mong đợi và kiểm tra các trường hợp biên. Sau khi kiểm thử mới đưa ra quyết định giữ, sửa hoặc loại bỏ.