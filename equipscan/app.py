# app.py — Giao diện chính của EquipScan (dùng thư viện Streamlit)
# Bước B3.2: tải ảnh → AI (Gemini) tự điền model/hãng/nhóm/thông số.

import streamlit as st          # tạo giao diện bằng Python thuần
import pandas as pd             # hiển thị bảng dữ liệu
from data import db             # lớp dữ liệu (đọc/ghi SQLite)
from logic import pricing       # lớp logic định giá (chuẩn hóa model, tra giá cũ)
from logic import ai_client     # lớp gọi AI (nhận diện ảnh bằng Gemini)

DANH_SACH_NHOM = [
    "MCCB", "MCB", "ACB", "Contactor", "Relay", "Timer", "Inverter",
    "Servo", "PLC", "HMI", "Nguồn Switching", "Cầu chì", "Cảm biến",
    "Biến tần", "Động cơ điện", "Khác",
]

st.set_page_config(page_title="EquipScan", page_icon="🔧")
db.khoi_tao_db()
st.title("🔧 EquipScan")

man_hinh = st.sidebar.radio("📂 Màn hình", ["Định giá mới", "Lịch sử"])

# =========================== MÀN HÌNH 1: ĐỊNH GIÁ MỚI ===========================
if man_hinh == "Định giá mới":
    st.subheader("Định giá mới")

    # Giá trị mặc định của các ô (giữ trong session_state để AI có thể điền vào).
    mac_dinh = {
        "model": "", "hang": "", "tinh_trang": "", "thong_so": "",
        "datasheet_link": "", "nhom": DANH_SACH_NHOM[0], "ghi_chu": "", "gia_chot": 0,
    }
    for k, v in mac_dinh.items():
        st.session_state.setdefault(k, v)

    # --- Tải ảnh + nút Nhận diện AI (nằm ngoài form) ---
    anh = st.file_uploader("📷 Ảnh thiết bị (để AI nhận diện — tùy chọn)",
                           type=["jpg", "jpeg", "png"])
    if anh is not None:
        st.image(anh, width=250)
        if st.button("🤖 Nhận diện bằng AI"):
            with st.spinner("Đang nhận diện bằng Gemini..."):
                kq = ai_client.nhan_dien(anh.getvalue(), anh.type)
            if not kq:
                st.error("Không nhận diện được (AI lỗi/hết hạn mức). Bạn nhập tay nhé.")
            else:
                # Đổ kết quả AI vào các ô (người dùng vẫn kiểm tra & sửa được).
                st.session_state["model"] = kq.get("model") or ""
                st.session_state["hang"] = kq.get("hang") or ""
                st.session_state["thong_so"] = kq.get("thong_so") or ""
                st.session_state["datasheet_link"] = kq.get("datasheet_link") or ""
                nhom_ai = kq.get("nhom") or ""
                if nhom_ai in DANH_SACH_NHOM:
                    st.session_state["nhom"] = nhom_ai
                st.success("✅ AI đã điền gợi ý — hãy kiểm tra & sửa nếu cần.")
                st.rerun()

    # --- Model nằm ngoài form để tra giá cũ ngay khi gõ/được AI điền ---
    model = st.text_input("Model", key="model", placeholder="VD: LS Metasol, S-N20...")
    if model.strip():
        gia_cu = pricing.lay_gia_cu_theo_model(model)
        if gia_cu:
            cac_gia = [r["gia_chot"] for r in gia_cu]
            chuoi_gia = ", ".join(f"{g:,}đ" for g in cac_gia)
            st.info(f"💡 Bạn từng định **model này {len(gia_cu)} lần**: {chuoi_gia}")
            if len(cac_gia) > 1:
                st.caption(f"Khoảng: {min(cac_gia):,}đ – {max(cac_gia):,}đ")
        else:
            st.caption("Chưa có lịch sử cho model này — hãy nhập ước lượng của bạn.")

    # --- Các ô còn lại trong form ---
    with st.form("form_dinh_gia"):
        nhom = st.selectbox("Nhóm thiết bị", DANH_SACH_NHOM, key="nhom")
        hang = st.text_input("Hãng (nhà sản xuất)", key="hang")
        tinh_trang = st.text_input("Tình trạng", key="tinh_trang",
                                   placeholder="VD: đã qua sử dụng, còn tốt ~90%")
        thong_so = st.text_area("Thông số (nếu có)", key="thong_so")
        datasheet_link = st.text_input("Link datasheet (nếu có)", key="datasheet_link")
        gia_chot = st.number_input("Giá chốt (VNĐ)", min_value=0, step=100_000, key="gia_chot")
        ghi_chu = st.text_area("Ghi chú", key="ghi_chu")

        da_bam_luu = st.form_submit_button("💾 Lưu")

    if da_bam_luu:
        if not model.strip():
            st.warning("⚠️ Bạn chưa nhập Model.")
        else:
            db.them_lan_dinh_gia({
                "nhom_thiet_bi": nhom, "hang": hang, "model": model,
                "tinh_trang": tinh_trang, "thong_so": thong_so,
                "datasheet_link": datasheet_link, "gia_chot": int(gia_chot),
                "ghi_chu": ghi_chu, "duong_dan_anh": "",
            })
            st.success(f"✅ Đã lưu định giá cho model **{model}** vào kho dữ liệu!")

# ============================= MÀN HÌNH 2: LỊCH SỬ =============================
else:
    st.subheader("Lịch sử định giá")

    danh_sach = db.lay_tat_ca()

    if not danh_sach:
        st.info("Chưa có dữ liệu. Hãy sang màn 'Định giá mới' để thêm.")
    else:
        st.caption(f"Tổng cộng {len(danh_sach)} lần định giá (mới nhất lên đầu).")
        df = pd.DataFrame(danh_sach)
        cot_hien = ["id", "ngay_gio", "nhom_thiet_bi", "hang", "model",
                    "tinh_trang", "gia_chot", "ghi_chu"]
        st.dataframe(df[cot_hien], use_container_width=True, hide_index=True)

        st.divider()
        st.markdown("### ✏️ Sửa một bản ghi")

        map_id = {r["id"]: r for r in danh_sach}
        chon_id = st.selectbox(
            "Chọn bản ghi cần sửa",
            list(map_id.keys()),
            format_func=lambda i: f'#{i} — {map_id[i]["model"]} ({map_id[i]["gia_chot"]:,}đ)',
        )

        rec = db.lay_theo_id(chon_id)
        if rec:
            with st.form("form_sua"):
                idx_nhom = (DANH_SACH_NHOM.index(rec["nhom_thiet_bi"])
                            if rec["nhom_thiet_bi"] in DANH_SACH_NHOM else 0)
                s_nhom = st.selectbox("Nhóm thiết bị", DANH_SACH_NHOM, index=idx_nhom)
                s_hang = st.text_input("Hãng", value=rec["hang"] or "")
                s_model = st.text_input("Model", value=rec["model"] or "")
                s_tinh_trang = st.text_input("Tình trạng", value=rec["tinh_trang"] or "")
                s_thong_so = st.text_area("Thông số", value=rec["thong_so"] or "")
                s_datasheet = st.text_input("Link datasheet", value=rec["datasheet_link"] or "")
                s_gia = st.number_input("Giá chốt (VNĐ)", min_value=0, step=100_000,
                                        value=int(rec["gia_chot"] or 0))
                s_ghi_chu = st.text_area("Ghi chú", value=rec["ghi_chu"] or "")

                da_cap_nhat = st.form_submit_button("✅ Cập nhật")

            if da_cap_nhat:
                if not s_model.strip():
                    st.warning("⚠️ Model không được để trống.")
                else:
                    db.cap_nhat_lan_dinh_gia(chon_id, {
                        "nhom_thiet_bi": s_nhom, "hang": s_hang, "model": s_model,
                        "tinh_trang": s_tinh_trang, "thong_so": s_thong_so,
                        "datasheet_link": s_datasheet, "gia_chot": int(s_gia),
                        "ghi_chu": s_ghi_chu,
                    })
                    st.success(f"✅ Đã cập nhật bản ghi #{chon_id}.")
                    st.rerun()
