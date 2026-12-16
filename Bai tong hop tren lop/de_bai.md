# Bài tập tổng hợp trên lớp: Trang nhận vé mời của Câu lạc bộ kịch Hậu Trường

- Môn IT-104, Session 04 (buổi thực hành). Làm tại lớp trong 30 phút cuối buổi, làm cá nhân.
- Tầng: Bắt buộc (cùng với tầng Bắt buộc của lab là điều kiện đạt buổi học)
- Mức AI: AI-0 (tự làm; không nhờ AI viết mã, không nhờ AI tìm lỗi; được mở lại bài đọc Session 01, Session 03 và trang vừa làm ở lab)
- Kiến thức: Session 01 và Session 03 (cùng `minlength` của lab), tổng hợp trong một trang nhỏ

## 1. Mục tiêu bài tập

- Tự dựng một trang có khung bằng thẻ ngữ nghĩa và một biểu mẫu ngắn, không có hướng dẫn từng chặng.
- Chọn phương thức gửi, kiểu ô, thuộc tính xác thực theo quy định của câu lạc bộ.
- Tự kiểm bằng script, trình kiểm W3C, gửi thử và ngăn Accessibility trước khi nộp.

## 2. Mô tả bối cảnh và yêu cầu bài toán (đầu vào, đầu ra)

- **Bối cảnh.** Câu lạc bộ kịch Hậu Trường phát vé mời miễn phí cho đêm diễn cuối năm. Năm ngoái các bạn xin vé bằng bình luận dưới bài đăng: có người xin năm vé, có người không nói suất nào, ban tổ chức đếm tay cả buổi tối. Năm nay câu lạc bộ muốn một trang nhận vé: mỗi bạn điền họ tên, thư điện tử, chọn một trong hai suất, tối đa hai vé. Họ tên, thư điện tử của người xin vé không được hiện trên thanh địa chỉ.
- **Dữ liệu đầu vào.**
  - `starter/index.html`: bộ khung tối thiểu.
  - `starter/noi_dung.txt`: toàn bộ chữ của trang, chép vào không đổi câu chữ.
  - Bảng các ô của biểu mẫu (gửi tới địa chỉ nhận `/nhan-ve`):

    | Nhãn | `id` | `name` | Quy định |
    |---|---|---|---|
    | Họ tên | `ho-ten` | `ho_ten` | Bắt buộc; ít nhất 2 ký tự |
    | Email | `email` | `email` | Bắt buộc; trình duyệt tự kiểm dạng thư điện tử; chữ gợi ý `ten@example.com` |
    | Suất 19 giờ, Suất 21 giờ | `suat-19`, `suat-21` | `suat` | Chọn đúng một suất, bắt buộc; giá trị gửi đi `suat_19`, `suat_21` |
    | Số vé | `so-ve` | `so_ve` | Bắt buộc; số từ 1 đến 2; giá trị ban đầu 1 |

    Câu "Suất diễn:" đứng đầu đoạn văn chứa hai lựa chọn suất. Cuối biểu mẫu là nút "Nhận vé" gửi biểu mẫu.

- **Kết quả đầu ra.** Một tệp `index.html` có tên trang trên tab "Nhận vé mời Hậu Trường" và các phần sau, theo đúng thứ tự:
  1. Phần đầu trang hiển thị: tên câu lạc bộ, rồi thanh điều hướng có hai liên kết "Vở diễn" (tới mục Vở diễn, `id="vo-dien"`) và "Nhận vé" (tới mục Nhận vé mời, `id="nhan-ve"`).
  2. Nội dung chính: tiêu đề của trang (tên đêm diễn), rồi hai mục. Mục "Vở diễn": một câu giới thiệu, rồi ngày diễn và nơi diễn là hai dòng ngang hàng, không có thứ tự. Mục "Nhận vé mời": một câu dẫn, rồi biểu mẫu.
  3. Chân trang: một câu.

  Không dùng `div` ở bất cứ đâu. Trang này không có nội dung phụ.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu bài tổng hợp, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu bài tổng hợp, 1280 px](mau/mau_1280.png)

### Bảng ví dụ minh họa đầu vào, đầu ra

| Trường hợp | Dữ liệu đầu vào | Kết quả kỳ vọng | Ghi chú nghiệp vụ |
| :--- | :--- | :--- | :--- |
| **Đủ và đúng** | Quách Thu Hà, `thuha@example.com`, Suất 21 giờ, 2 vé | Trình duyệt cho gửi. Mở tệp trực tiếp: địa chỉ chuyển tới `file:///<ổ đĩa>:/nhan-ve`, không có dữ liệu trên địa chỉ. Máy chủ thử của người soạn nhận thân yêu cầu `ho_ten=Qu%C3%A1ch+Thu+H%C3%A0&email=thuha%40example.com&suat=suat_21&so_ve=2` | Họ tên, thư điện tử không hiện trên địa chỉ và lịch sử |
| **Họ tên quá ngắn** | Họ tên gõ `H`, các ô khác đúng | Bị chặn, con trỏ ở ô Họ tên | Ít nhất 2 ký tự |
| **Chưa chọn suất** | Đủ các ô khác, không bấm suất nào | Bị chặn, con trỏ ở nút Suất 19 giờ | Cả nhóm hai nút là một lựa chọn bắt buộc |
| **Xin quá số vé** | Số vé 3 | Bị chặn, con trỏ ở ô Số vé | Tối đa 2 vé mỗi bạn |
| **Vùng của trang** | Mở ngăn Accessibility | 4 vùng: banner, navigation, main, contentinfo | Không có nội dung phụ nên không có complementary |

## 3. Các bước thực hiện và quy định kỹ thuật

- **Tài nguyên và môi trường.** VS Code, trình duyệt nhân Chromium, Python từ bản 3.10. Làm ngay trong `starter/index.html`; giữ thư mục `cong_cu` nằm cạnh thư mục bài.
- **Yêu cầu kỹ thuật.**
  - Chỉ dùng kiến thức Session 01, Session 03 và `minlength`. Không CSS (kể cả thuộc tính `style`), không JavaScript, không ARIA, không thẻ và thuộc tính chưa học (`fieldset`, `legend`, `checked`, `selected`, `title`...), không `div`.
  - Quy ước mã của môn: thụt lề 2 khoảng trắng; thẻ không rỗng nào cũng có thẻ đóng; một `h1`; `id` nối bằng gạch ngang, `name` nối bằng gạch dưới; nhãn đứng riêng, gắn với ô bằng `for` trùng `id`; mỗi cặp nhãn và ô nằm trong một đoạn văn.
  - Tự kiểm: `python kiem_tra.py` (chạy trong thư mục bài); trình kiểm W3C không lỗi và không cảnh báo (bắt buộc khi có mạng); mở tệp trực tiếp, gửi thử các trường hợp ở bảng trên; ngăn Accessibility.

  Lưu ý: bài không có hướng dẫn từng bước. Bạn tự quyết định thứ tự làm và thẻ dùng cho từng phần.

## 4. Checklist đánh giá kết quả (nghiệm thu)

- [ ] `python kiem_tra.py` báo mọi mục đạt.
- [ ] Trình kiểm W3C: 0 lỗi, 0 cảnh báo.
- [ ] Gửi thử đủ năm trường hợp ở bảng ví dụ, kết quả đúng như cột "Kết quả kỳ vọng".
- [ ] Ngăn Accessibility: 4 vùng; bấm chữ của từng nhãn, con trỏ vào đúng ô.
- [ ] Ở chế độ thiết bị 390 px: đọc được, không phải cuộn ngang.
- [ ] Mã thụt lề 2 khoảng trắng, không còn chú thích của tệp khởi đầu.

## Chấm điểm và nộp bài

- Chấm tự động bằng `kiem_tra.py` của bạn và một bộ kiểm tra của giảng viên không công bố (kiểm thêm những điều đề đã nêu: từng phần nằm đúng mục, đúng thứ tự, chữ gợi ý và giá trị ban đầu của các ô). Giảng viên xem thêm kết quả trình kiểm, gửi thử và hiển thị ở 390 px.
- Nộp tệp `.zip` đặt tên `[Tên lớp]_IT104_Session04_TaiLop` (ví dụ `CNTT1_IT104_Session04_TaiLop.zip`), bên trong là thư mục `starter` gồm `index.html`. Nộp theo kênh giảng viên thông báo.
