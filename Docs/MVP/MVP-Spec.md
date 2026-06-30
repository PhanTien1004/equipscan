# MVP-Spec — EquipScan (Công cụ định giá cá nhân)
### Bộ tài liệu MVP · Tài liệu để code từ đó

---

## Thông tin tài liệu

| Trường | Nội dung |
|---|---|
| Mã | MVP-Spec |
| Phiên bản | **v1.1 (🔒 ĐÃ KHÓA)** |
| Ngày | 30/06/2026 |
| Trạng thái | **✅ Approved – Đã khóa (30/06/2026)** |
| Phạm vi | MVP cá nhân: 1 người làm, 2–3 tháng, miễn phí, chỉ phục vụ nhà sáng lập |
| Neo tầm nhìn | A01-Vision v1.1 (đây là Tầm 1) |
| Tài liệu kế | Tech-Setup (stack & cách dựng) |

> ## 🧭 Nguyên tắc tối cao
> **AI chỉ là GỢI Ý. Người dùng (anh/chị) luôn là người QUYẾT ĐỊNH cuối cùng.** Mọi thứ AI điền đều có thể sửa hoặc bỏ qua; app vẫn hoạt động đầy đủ kể cả khi không có AI.

---

## 1. Mục tiêu & phạm vi

Xây một **công cụ desktop cá nhân** giúp nhà sáng lập **định giá thiết bị điện công nghiệp cũ nhanh & tự tin hơn**, đồng thời **lưu lại mọi lần định giá** làm dữ liệu cho tương lai.

**5 chức năng cốt lõi (và chỉ 5):**
1. **Tải ảnh** thiết bị (chụp bằng điện thoại → đưa lên app desktop).
2. **Nhận diện model & hãng** bằng AI miễn phí.
3. **Gợi ý thông số và link datasheet** *(không phải lấy datasheet gốc)*.
4. **Hiện "Giá anh/chị từng định cho model này"** *(từ lịch sử)* + nhập tay.
5. **Lưu lịch sử định giá** và xem lại.

---

## 2. Người dùng & bối cảnh

- **Người dùng duy nhất:** nhà sáng lập.
- **Khi nào dùng:** lúc nhập hàng / định giá một thiết bị cũ.
- **Mục tiêu:** ra một con số giá có cơ sở trong **dưới 1 phút**, và không phải nhớ trong đầu.

---

## 3. Luồng chính (happy path)

```
1. Mở app → bấm "Định giá mới"
2. Tải ảnh thiết bị (từ điện thoại)
3. Bấm "Nhận diện" → AI ĐIỀN SẴN: Hãng, Model, Nhóm, Thông số chính, Link datasheet
   → Nếu AI lỗi/không trả kết quả: bỏ qua, anh/chị NHẬP TAY bình thường (app vẫn chạy đủ)
4. Anh/chị XEM LẠI và sửa nếu AI sai (con người quyết định cuối cùng)
5. App hiện "Giá anh/chị từng định cho model này": các lần trước đã định giá model đó
   (nếu chưa có → ô trống để nhập ước lượng)
6. Anh/chị nhập "Giá chốt" + ghi chú (tình trạng...)
7. Bấm "Lưu" → bản ghi vào lịch sử
8. Xem/sửa lại bất cứ lúc nào ở màn hình "Lịch sử"
```

---

## 4. Đặc tả 5 chức năng

| # | Chức năng | Đầu vào | Xử lý | Đầu ra | AI / Thủ công |
|---|---|---|---|---|---|
| 1 | Tải ảnh | File ảnh | Lưu ảnh vào thư mục cục bộ | Ảnh hiển thị | Thủ công |
| 2 | Nhận diện model | Ảnh | Gọi AI đa phương thức miễn phí | Hãng, Model, Nhóm (điền sẵn, **sửa được**) | **AI** + người sửa |
| 3 | Gợi ý thông số & link datasheet | Model/hãng | AI trả về **thông số chính** + tạo **link tìm kiếm** datasheet | Ô thông số (sửa được) + nút mở link | **AI** *(thông số AI đoán → cần xem lại)* |
| 4 | Giá anh/chị từng định cho model này | Model | Truy vấn lịch sử cùng model → liệt kê **giá chốt** cũ | "Các lần trước: 1.2tr, 1.3tr…" hoặc "chưa có" | Tự động (từ dữ liệu) |
| 5 | Lưu lịch sử | Toàn bộ thông tin | Ghi 1 bản ghi vào CSDL cục bộ | Bản ghi trong "Lịch sử" | Tự động |

**Quy tắc hành vi quan trọng:**
- **Khi AI lỗi / mất mạng / hết hạn mức:** app **không chặn** — anh/chị nhập tay toàn bộ như bình thường. AI chỉ là lớp tăng tốc tùy chọn.
- **Khớp "giá từ lịch sử" (chức năng #4):** so khớp theo **model đã chuẩn hóa** — *không phân biệt hoa/thường, đã bỏ khoảng trắng* (vd "LS MetaSol" = "ls metasol"). Khớp mờ hơn để sau.

---

## 5. Dữ liệu cần lưu (mô hình tối thiểu — 1 bảng)

Bảng `lan_dinh_gia` (mỗi lần định giá = 1 dòng):

| Cột | Kiểu | Ý nghĩa |
|---|---|---|
| `id` | số | Khóa chính |
| `ngay_gio` | thời gian | Lúc định giá |
| `duong_dan_anh` | chữ | Đường dẫn ảnh đã lưu |
| `nhom_thiet_bi` | chữ | **Chọn từ dropdown danh sách cố định + "Khác"** (xem dưới) |
| `hang` | chữ | Nhà sản xuất |
| `model` | chữ | Mã model |
| `tinh_trang` | chữ | Tình trạng *(chữ tự do ở MVP; chuẩn hóa sau)* |
| `thong_so` | chữ dài | Thông số chính (AI gợi ý, sửa được) |
| `datasheet_link` | chữ | Link tra cứu |
| `gia_chot` | số | Giá anh/chị quyết |
| `ghi_chu` | chữ dài | Ghi chú tự do |

> ✂️ **Đã bỏ cột `gia_tham_khao`** — giá gợi ý được **suy ra tại chỗ** từ lịch sử (không cần lưu) → CSDL gọn hơn.

**Danh sách dropdown `nhom_thiet_bi` (cố định):**
MCCB · MCB · ACB · Contactor · Relay · Timer · Inverter · Servo · PLC · HMI · Nguồn Switching · Cầu chì · Cảm biến · Biến tần · Động cơ điện · **Khác**
*(Ghi chú nhỏ khi build: "Inverter" và "Biến tần" thực ra cùng nghĩa — có thể gộp 1 mục.)*

> 🧩 *Bền vững & mở rộng (A01):* giữ **logic định giá** và **gọi AI** thành module riêng → sau này tách bảng hoặc đổi giao diện **không phải viết lại lõi**.

---

## 6. Màn hình tối thiểu (chỉ 2)

1. **Định giá mới** — tải ảnh, nhận diện, xem/sửa, nhập giá, lưu.
2. **Lịch sử** — danh sách bản ghi; **bấm 1 dòng để xem/sửa ngay tại chỗ** *(đã gộp màn "Chi tiết" vào đây)*.

---

## 7. NGOÀI phạm vi (không làm trong MVP)

❌ Đa người dùng, đăng nhập, phân quyền · ❌ Web/cloud/đồng bộ nhiều máy · ❌ Crawl giá/datasheet tự động · ❌ Mạng lưới, bán dữ liệu, dashboard · ❌ Tự huấn luyện model CV/OCR · ❌ Tối ưu hiệu năng / nghìn người dùng · ❌ **Tìm kiếm/lọc nâng cao & xuất CSV** *(nguyên bước B4 cũ — để sau khi nhiều bản ghi)*.

---

## 8. Thứ tự build (đúng bậc thang: Xây → Chạy)

| Bước | Làm | Sau bước này có gì chạy được |
|---|---|---|
| **B1** | Khung app + CSDL + màn "Định giá mới" với **NHẬP TAY** (chưa AI) + màn "Lịch sử" | **Đã là công cụ ghi & tra lịch sử định giá chạy được** |
| **B2** | Thêm **"Giá anh/chị từng định cho model này"** (truy vấn theo model đã chuẩn hóa) | Định giá nhanh hơn nhờ tham khảo quá khứ |
| **B3** | Thêm **nhận diện AI** (tải ảnh → gọi AI trả **JSON có cấu trúc** → điền sẵn → người sửa) | Trải nghiệm "tải ảnh → ra thông tin" |

> 💡 Sau **B1**, anh/chị đã có **công cụ chạy được + bắt đầu tích lũy dữ liệu thật**, kể cả khi AI chưa xong. *(Bước B4 cũ đã chuyển sang "ngoài phạm vi".)*
>
> 🎯 **B1–B2 là MVP lõi BẮT BUỘC; B3 (tích hợp AI) là mục tiêu PHỤ** — nếu tích hợp AI khó/chậm, MVP vẫn coi là đạt khi B1–B2 chạy (đồng bộ với A05-CompanyRoadmap).

---

## 9. Tiêu chí "MVP chạy được" (Definition of Done)

**Lõi (BẮT BUỘC — B1–B2):** Trên máy desktop, **miễn phí**, có thể: **nhập** một thiết bị → thấy giá mình từng định cho model này → nhập giá chốt → **lưu** → **xem/sửa lại** trong lịch sử. Không lỗi chặn ở luồng chính.

**Mục tiêu phụ (B3 — nếu kịp):** thêm tải ảnh → AI gợi ý model/hãng/thông số → sửa nếu sai. *(Nhập tay luôn dùng được nếu AI lỗi/chưa làm.)*

---

*Tài liệu thuộc bộ MVP — EquipScan. Phiên bản v1.0 — ✅ Approved, 🔒 ĐÃ KHÓA (30/06/2026).*

**Changelog:** v0.1 (29/06) bản nháp đầu · v0.2 (29/06) cập nhật sau rà soát Senior PM (làm rõ hành vi AI lỗi / dropdown nhóm / khớp model; bỏ cột gia_tham_khao; gộp màn Chi tiết; đưa tìm kiếm-CSV ra ngoài phạm vi; đổi cách diễn đạt tránh hiểu nhầm) · **v1.0 (30/06) Approved & khóa.** · **v1.1 (30/06) đồng bộ với A05: B1–B2 = MVP lõi bắt buộc, B3/AI = mục tiêu phụ.**
