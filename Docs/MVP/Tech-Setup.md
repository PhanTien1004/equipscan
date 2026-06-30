# Tech-Setup — EquipScan MVP
### Bộ tài liệu MVP · Định hướng công nghệ & cách dựng

---

## Thông tin tài liệu
| Trường | Nội dung |
|---|---|
| Mã | Tech-Setup |
| Phiên bản | **v1.0 (🔒 ĐÃ KHÓA)** |
| Ngày | 30/06/2026 |
| Trạng thái | **✅ Approved – Đã khóa (30/06/2026)** |
| Neo | MVP-Spec v1.1, A01-Vision (nguyên tắc kiến trúc) |
| Phạm vi | **Định hướng** (chọn công nghệ + cách dựng) — *không* viết code, *không* thiết kế schema chi tiết |

---

## 1. Mục tiêu tài liệu
Chọn **bộ công nghệ miễn phí, dễ học** và **cách dựng môi trường** để một người mới **bắt đầu code MVP** được ngay, mà vẫn **mở rộng sau không phải viết lại lõi**.

## 2. Tiêu chí chọn công nghệ
Miễn phí · dễ học · kịp 2–3 tháng · mở rộng được. *(Đúng A03-CoreValues: "đơn giản trước, tối ưu sau".)*

## 3. Stack đề xuất

| Thành phần | Chọn | Lý do | Phương án thay thế |
|---|---|---|---|
| **Ngôn ngữ** | **Python** | Tốt nhất cho gọi AI + xử lý ảnh; dễ học nhất | — |
| **Giao diện** | **Streamlit** | Python thuần, dễ nhất để ra công cụ; **chạy cục bộ, mở trong trình duyệt trên máy** (hoạt động như app desktop cá nhân) | **Flet** (cửa sổ desktop thật) |
| **CSDL** | **SQLite** | Miễn phí, không cần cài server, 1 file, hợp 1 người dùng | — |
| **AI nhận diện** | **Google Gemini (gói free)** | Đa phương thức (đọc ảnh), API dễ; *(hạn mức free cần xác nhận khi đăng ký)* | **Ollama** local (offline) |
| **Quản lý gói** | **venv + pip** | Chuẩn, miễn phí | — |

## 4. Kiến trúc tối giản (4 lớp tách rời)
*(Tách lớp để đổi giao diện/AI sau mà không đụng lõi — A01 nguyên tắc #3.)*

```
[ Giao diện (Streamlit) ]   ← thay được (sau có thể đổi web/Flet)
          ↕
[ Logic nghiệp vụ ]          ← BỀN (định giá, chuẩn hóa model)
          ↕                ↘
[ Dữ liệu (SQLite) ]      [ Module AI (Gemini) ]  ← thay được
   ← BỀN
```
- **Giao diện:** hiển thị, nhận thao tác.
- **Logic:** định giá, **chuẩn hóa model** (hoa/thường, bỏ khoảng trắng — MVP-Spec §4), điều phối.
- **Dữ liệu:** đọc/ghi bảng `lan_dinh_gia` (đã định ở MVP-Spec §5).
- **Module AI:** gọi Gemini → trả **JSON có cấu trúc**; **tách riêng** để lỗi/đổi nhà cung cấp không ảnh hưởng lõi.

## 5. Cấu trúc thư mục dự án (gợi ý)
```
equipscan/
├── app.py              # Lớp giao diện (Streamlit)
├── logic/
│   ├── pricing.py      # định giá + chuẩn hóa model
│   └── ai_client.py    # module gọi AI (tách riêng)
├── data/
│   └── db.py           # đọc/ghi SQLite
├── images/             # ảnh đã tải lên
├── requirements.txt    # danh sách thư viện
└── .env                # API key (KHÔNG đưa lên git)
```

## 6. Các bước dựng môi trường (để chạy thử "Hello")
1. Cài **Python 3.x** + **VS Code** (đều miễn phí).
2. Tạo **môi trường ảo**: `python -m venv venv` rồi kích hoạt.
3. Cài thư viện: `pip install streamlit python-dotenv` + SDK của Gemini.
4. Đăng ký **API key Gemini miễn phí**, lưu vào `.env`.
5. Chạy `streamlit run app.py` với 1 dòng "Hello" → xác nhận môi trường OK.

→ Sau bước này, sẵn sàng **code B1** (MVP-Spec §8).

## 7. Hướng dùng AI miễn phí (định hướng, không code)
- Gửi **ảnh + câu lệnh** yêu cầu AI trả về **JSON**: `{hãng, model, nhóm, thông số, link_datasheet}`.
- **Xử lý lỗi:** bọc try/except — nếu lỗi/mất mạng/hết hạn mức → **bỏ qua, cho nhập tay** (đúng MVP-Spec, GT2).
- **Bảo mật:** API key để trong `.env`, không viết thẳng vào code.
- **Lưu ý:** hạn mức gói free thay đổi theo thời gian → **xác nhận khi đăng ký**, đừng giả định.

## 8. Vì sao "mở rộng được mà không viết lại"
Logic + Dữ liệu **không phụ thuộc** Streamlit hay Gemini. Sau này đổi sang web/nhiều người dùng hoặc đổi nhà cung cấp AI → chỉ thay **lớp ngoài**, **lõi giữ nguyên**.

## 9. Liên kết & tiêu chí "đủ tốt"
- Phục vụ **MVP-Spec v1.1**; tôn trọng nguyên tắc kiến trúc **A01**.
- **Đủ tốt khi:** một người mới đọc xong **dựng được môi trường và bắt đầu code B1**, mọi thứ miễn phí.

---

*Bộ tài liệu MVP — EquipScan. Phiên bản v1.0 — ✅ Approved, 🔒 ĐÃ KHÓA (30/06/2026).*

**Changelog:** v0.1 (30/06) bản nháp (Python + Streamlit + SQLite + Gemini free) · **v1.0 (30/06) Approved & khóa.**
