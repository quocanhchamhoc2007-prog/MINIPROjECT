NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION
1. Các cuộc trò chuyện với AI (Phần 2)
STT	Công cụ	Link chia sẻ	Dùng cho mục nào
1	ChatGPT	Chưa tạo link chia sẻ – bổ sung link sau khi chia sẻ cuộc trò chuyện	Hỗ trợ hoàn thiện chương trình menu main.py; giải thích luồng xử lý 10 chức năng; rà soát cách kết nối TramSac, LichSac, tien_sac và do_hieu_nang.
Lưu ý: Không tự điền một URL giả. Sau khi tạo link chia sẻ cuộc trò chuyện trên ChatGPT, thay nội dung ở cột “Link chia sẻ” bằng link thật.

2. Giữ – sửa – loại bỏ (ai_thong_ke.py)
Bảng dưới là phương án rà soát theo ý nghĩa tên hàm. Cần đối chiếu với mã nguồn ai_thong_ke.py và yêu cầu SRS của nhóm trước khi chốt quyết định cuối cùng.
Hàm	Quyết định (giữ / sửa / loại bỏ)	Dữ liệu thử chứng minh	Lý do
ai_tong_kwh	Giữ nếu đã cộng đúng tổng kWh; sửa nếu chưa xử lý danh sách rỗng hoặc dữ liệu không hợp lệ	Danh sách phiên có kWh [10, 5.5, 0] → tổng 15.5; danh sách rỗng [] → 0	Chức năng tính tổng kWh cần thiết cho thống kê. Cần bảo đảm phiên có kWh bằng 0 vẫn được xử lý đúng và không phát sinh lỗi khi danh sách rỗng.
ai_bo_phien_xong	Giữ nếu chỉ loại các phiên đã hoàn tất; sửa nếu xóa nhầm phiên đang sạc/chờ hoặc làm mất thứ tự dữ liệu	Danh sách trạng thái [“cho”, “xong”, “dang_sac”, “xong”] → còn [“cho”, “dang_sac”]	Chức năng dọn các phiên đã hoàn tất có ích để danh sách phiên đang hoạt động không chứa dữ liệu cũ. Cần kiểm tra cả trường hợp không có phiên nào hoàn tất và tất cả phiên đều hoàn tất.
ai_dem_luot	Giữ nếu đếm đúng số lượt theo điều kiện nghiệp vụ; sửa nếu đếm cả phiên không thuộc trạng thái cần thống kê	Danh sách có 3 phiên hợp lệ và 1 phần tử không thỏa điều kiện → kết quả phải là 3 (theo điều kiện đếm được quy định trong SRS)	Hàm thống kê số lượt có thể tái sử dụng. Điều kiện đếm phải thống nhất với định nghĩa “lượt” trong SRS, tránh đếm trùng hoặc đếm nhầm trạng thái.
Ghi chú khi hoàn thiện bảng
- Chỉ ghi “Giữ” khi đã đọc mã nguồn và kiểm thử đạt.
- Nếu phải thay đổi điều kiện, kiểu dữ liệu, cách duyệt hoặc xử lý trường hợp biên thì ghi “Sửa” và mô tả đúng thay đổi đã thực hiện.
- Chỉ ghi “Loại bỏ” khi hàm không thuộc yêu cầu, bị trùng chức năng hoặc không được phần còn lại của chương trình sử dụng.
- Thay dữ liệu ví dụ trong bảng bằng dữ liệu và kết quả thực tế khi chạy chương trình của nhóm. Không ghi kết quả “đã chạy” nếu chưa thực sự kiểm thử.
3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện
Trường hợp: AI giả định tên phương thức và thuộc tính của TramSac trong main.py
Đoạn mã AI gợi ý:
ket_qua = tram.xe_den(bien_so, pin)

print(noi(tram.hang_uu_tien))
print(noi(tram.hang_thuong))
Vấn đề phát hiện:

Đây là đoạn mã AI đề xuất dựa trên giả định về cấu trúc lớp TramSac. Tại thời điểm viết main.py, AI chưa đối chiếu được toàn bộ nội dung tram_sac.py, nên chưa thể khẳng định các tên xe_den, hang_uu_tien và hang_thuong đúng với chương trình thực tế. Nếu lớp sử dụng tên phương thức hoặc thuộc tính khác, chương trình có thể báo AttributeError.

Dữ liệu/cách kiểm tra làm lộ vấn đề:
- Mở file tram_sac.py, kiểm tra tên chính xác của các phương thức và thuộc tính trong lớp TramSac.
- Chạy chức năng 1 để kiểm tra thao tác tiếp nhận xe.
- Chạy chức năng 4 để kiểm tra việc đọc và hiển thị hai hàng chờ.
- Nếu tên gọi trong main.py không tồn tại trong lớp, Python sẽ báo lỗi thuộc tính khi thực hiện chức năng tương ứng.
Cách sửa:

Đối chiếu main.py với giao diện thực tế của lớp TramSac, sau đó đổi lời gọi phương thức và tên thuộc tính cho khớp. Không tự tạo thêm thuộc tính mới chỉ để làm cho menu chạy được; cần sử dụng đúng cấu trúc dữ liệu đã triển khai trong phần nghiệp vụ.
Bài học rút ra
Mã do AI gợi ý cần được xem là bản nháp, không mặc định là chính xác. Trước khi tích hợp, cần kiểm tra chữ ký hàm, tên thuộc tính, kiểu dữ liệu đầu vào/đầu ra và các trường hợp biên. Sau khi tích hợp, chạy từng lựa chọn menu và đối chiếu kết quả với yêu cầu SRS.