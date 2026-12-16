"""Bài tổng hợp tại lớp Session 04 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài.")

k = BaiKiem(__file__, "tổng hợp tại lớp Session 04")
k.bo_khung(tieu_de="Nhận vé mời Hậu Trường")
k.dong_the()
k.long_nhau()
k.khong_dung_s03(cho_phep=("minlength",))
k.dan_y([(1, "Đêm diễn cuối năm: Chiếc Ô Bỏ Quên"), (2, "Vở diễn"), (2, "Nhận vé mời")])
# Khung trang
k.vung("header", "Phần đầu trang hiển thị (header) ngay trong body, chứa thanh điều hướng", chua=("nav",))
k.nav_co_lien_ket("Thanh điều hướng có hai liên kết tới hai mục", so_it_nhat=2,
                  cac_lien_ket=[("Vở diễn", "#vo-dien"), ("Nhận vé", "#nhan-ve")])
k.mot_main()
k.vung("footer", "Chân trang (footer) ngay trong body")
k.thu_tu_vung(["header", "main", "footer"], "Các vùng theo thứ tự: header, main, footer")
k.so_vung("Trang có bốn vùng: banner, navigation, main, contentinfo", dung=4,
          phai_co=("banner", "navigation", "main", "contentinfo"))
k.khong_con("div", "Không dùng div", "mọi phần của trang viết bằng thẻ ngữ nghĩa.")
# Biểu mẫu
k.bieu_mau("Biểu mẫu gửi tới /nhan-ve bằng post", action="/nhan-ve", method="post")
k.o_nhap("ho_ten", "Ô Họ tên: đúng kiểu, có nhãn, bắt buộc", kieu="text", nhan="Họ tên", bat_buoc=True)
k.o_thuoc_tinh("ho_ten", "Ô Họ tên: tối thiểu 2 ký tự", {"minlength": "2"})
k.o_nhap("email", "Ô Email: đúng kiểu, có nhãn, bắt buộc", kieu="email", nhan="Email", bat_buoc=True)
k.nhom_chon("suat", "Suất diễn: hai nút chọn một cùng nhóm, bắt buộc chọn", kieu="radio",
            cac_gia_tri=["suat_19", "suat_21"], cac_nhan=["Suất 19 giờ", "Suất 21 giờ"], bat_buoc=True)
k.o_nhap("so_ve", "Ô Số vé: đúng kiểu, có nhãn, bắt buộc, từ 1 đến 2", kieu="number", nhan="Số vé", bat_buoc=True, min="1", max="2")
k.nut("submit", "Nhận vé", "Nút Nhận vé gửi biểu mẫu")
k.o_trong_bieu_mau()
k.moi_o_co_nhan()
k.moi_o_co_name()
k.quy_uoc_id_name()
k.head_dung_cho()
k.khong_div_thay_vung()
k.section_co_tieu_de()
k.lien_ket_trong_trang()
k.ket_luan()
