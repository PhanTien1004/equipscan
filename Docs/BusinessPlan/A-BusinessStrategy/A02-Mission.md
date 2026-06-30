# A02 – MISSION (Sứ mệnh)
### Business Plan v2.0 · Nhóm A – Chiến lược kinh doanh

---

## 1. Thông tin tài liệu
| Trường | Nội dung |
|---|---|
| Mã tài liệu | A02-Mission |
| Phiên bản | **v1.0 (🔒 ĐÃ KHÓA)** |
| Ngày cập nhật | 30/06/2026 |
| Trạng thái | **✅ Approved – Đã khóa (30/06/2026)** |
| Người soạn | Nhà sáng lập / CEO (vai trò PM + Chiến lược) |
| Phương pháp | Tuyên bố sứ mệnh + Golden Circle (Why → How → What) · Trọng tâm: trao quyền cho nhà buôn |
| Neo | A01-Vision v1.1 |
| Tài liệu liên quan | A01-Vision, A03-CoreValues, A04-LongTermStrategy, B01-ProductVision, D01-DataCollection |

---

## 2. Mục tiêu tài liệu
Xác định **việc EquipScan làm mỗi ngày, cho ai, tạo ra giá trị gì** — biến tầm nhìn (A01) thành kim chỉ nam hành động hiện tại, và làm **bộ lọc quyết định** khi phân vân.

---

## 3. Phân biệt Vision vs Mission *(để không trùng A01)*
| | Vision (A01) | Mission (A02) |
|---|---|---|
| Câu hỏi | Ta đi **đâu**? | Ta làm **gì mỗi ngày**, cho **ai**? |
| Thì | Tương lai (2031) | Hiện tại |
| Nội dung | Chuẩn dữ liệu giá ngành (khát vọng) | Trao quyền định giá cho nhà buôn (việc làm) |

---

## 4. Tuyên bố sứ mệnh

> ## 🎯 Sứ mệnh
> **"EquipScan giúp người mua bán thiết bị điện công nghiệp cũ định giá tự tin và chính xác — bằng cách biến mỗi lần định giá thành dữ liệu giá đáng tin cậy."**

**Giải nghĩa từng vế:**
- *"giúp người mua bán thiết bị điện công nghiệp cũ"* → **người dùng lõi**. *Hiện tại (theo mỏ neo A01 v1.1): chính nhà sáng lập;* về sau có thể mở ra nhà buôn khác.
- *"định giá tự tin và chính xác"* → **công việc cốt lõi**: bớt mua hớ, bán đúng giá.
- *"biến mỗi lần định giá thành dữ liệu giá đáng tin cậy"* → **cơ chế** vừa phục vụ người dùng, vừa bồi đắp con hào dữ liệu (nối thẳng A01).

---

## 5. Golden Circle: Why → How → What

### 5.1. WHY — *Niềm tin cốt lõi*
Chúng ta tin **không ai nên thua thiệt khi mua bán thiết bị cũ chỉ vì thông tin giá mờ đục và bị khóa trong đầu vài người**. Định giá xứng đáng dựa trên **bằng chứng, không phải phỏng đoán**. *(Chính niềm tin dẫn tới Vision A01.)*

### 5.2. HOW — *Cách làm khác biệt*
1. **Dữ liệu THỰC từ người trong nghề:** ghi **mọi lần định giá, kể cả lần không chốt** — không phải giá rao vặt hay AI đoán.
2. **Trao quyền, không thay thế:** con người trong vòng lặp — **AI chỉ gợi ý, người dùng quyết định**; mỗi lần sửa là một bài học cho hệ thống.
3. **Dùng AI đại trà cho việc đại trà, xây độc quyền cho việc cốt lõi:** nhận diện thì tận dụng AI miễn phí; **dữ liệu định giá** mới là thứ ta tự xây.
4. **Bảo vệ người đóng góp:** dữ liệu giao dịch cá nhân **ẩn danh & riêng tư**; chỉ chỉ số tổng hợp mới chia sẻ.

### 5.3. WHAT — *Việc làm & sản phẩm hằng ngày*
- **Hiện tại (Tầm 1 – MVP cá nhân):** một **trợ lý định giá** — chụp/nhập một thiết bị → gợi ý model/thông số + **khoảng giá có ngữ cảnh** (theo tình trạng) → người dùng xác nhận/sửa → **ghi lại giá thực**.
- **Đằng sau:** mỗi lần dùng **tự động nuôi kho dữ liệu giá**.
- **Về lâu dài (tùy chọn):** kho dữ liệu kết tinh thành **chỉ số giá tham chiếu** (A01, Tầm 3).

---

## 6. Chúng ta phục vụ ai & tạo giá trị gì
| Đối tượng | Giá trị (hiện tại → tương lai) |
|---|---|
| **Nhà sáng lập / nhà buôn** *(lõi)* | Định giá tự tin, nhanh, bớt rủi ro; giá riêng được bảo mật |
| Nhà máy / người mua | *(sau)* Mua đúng giá trị thực |
| Tổ chức tài chính | *(tùy chọn, Tầm 3)* Chuẩn dữ liệu định giá tài sản |

---

## 7. Sứ mệnh làm bộ lọc quyết định
Khi phân vân, hỏi: **"Việc này có giúp định giá tự tin hơn VÀ làm dày dữ liệu đáng tin cậy không?"**
- *Ví dụ:* giữa "thêm nút chia sẻ mạng xã hội" và "nút ghi lại giá thực nhanh" → **chọn cái sau** (phục vụ trực tiếp sứ mệnh).

---

## 8. Hàm ý cho sản phẩm & kiến trúc *(PM/CTO)*
Sứ mệnh "biến mỗi lần định giá thành dữ liệu" đặt ra yêu cầu:
1. **Cực ít ma sát** — bận rộn vẫn dùng được, nếu không thì **không có dữ liệu**.
2. **Bắt dữ liệu ở mọi lần định giá** (kể cả không chốt) là tính năng hạng nhất.
3. **Sửa kết quả = tín hiệu huấn luyện** (nối A01 Mục 9; sau này C07-HumanReviewFlow).
4. **Bảo vệ & ẩn danh dữ liệu cá nhân từ lõi** (A01 nguyên tắc #6).

---

## 9. Liên kết & phụ thuộc
Hiện thực hóa **A01-Vision**; định hướng **A03-CoreValues** (hành xử để hoàn thành sứ mệnh), **A04-LongTermStrategy**, **B01-ProductVision**, **D01-DataCollection**.

---

## 10. Giả định & điểm cần kiểm chứng
1. Người dùng **chịu dùng** công cụ ở mọi lần định giá (kiểm chứng bằng chính nhà sáng lập trước).
2. Việc "ghi lại giá thực" **đủ ít ma sát** để không bị bỏ qua.

---

## 11. Tiêu chí "đủ tốt" & lịch rà soát
- **Đủ tốt khi:** sứ mệnh một câu, dễ nhớ; phân biệt rạch ròi với Vision; dùng được làm **bộ lọc quyết định** thật.
- **Rà soát:** mỗi 12 tháng, hoặc khi người dùng lõi / mô hình thay đổi.

---

*Tài liệu thuộc bộ Business Plan v2.0 — EquipScan. Phiên bản v1.0 — ✅ Approved, 🔒 ĐÃ KHÓA (30/06/2026).*

**Changelog:** v0.1 (30/06) bản nháp theo phương án M1 (trao quyền cho nhà buôn) + Golden Circle, nhất quán A01 v1.1 · **v1.0 (30/06) Approved & khóa.**
