# logic/pricing.py — Lớp LOGIC định giá.
# Tách riêng khỏi giao diện và dữ liệu (đúng kiến trúc Tech-Setup):
# - chuẩn hóa model để so khớp
# - tra "giá mình từng định cho model này" từ lịch sử

from data import db


def chuan_hoa_model(s: str) -> str:
    """Chuẩn hóa model để SO KHỚP (theo MVP-Spec):
    bỏ khoảng trắng + chuyển chữ thường.
    VD: 'LS Metasol' và 'ls metasol' đều thành 'lsmetasol'.
    """
    if not s:
        return ""
    return s.replace(" ", "").lower()


def lay_gia_cu_theo_model(model: str) -> list:
    """Trả về danh sách các lần định giá CŨ có cùng model (sau khi chuẩn hóa).
    Mỗi phần tử là một dict bản ghi (có gia_chot, ngay_gio, tinh_trang...).
    """
    muc_tieu = chuan_hoa_model(model)
    if not muc_tieu:
        return []
    # Lấy tất cả rồi lọc theo model đã chuẩn hóa (đơn giản, đủ cho quy mô cá nhân).
    return [
        r for r in db.lay_tat_ca()
        if chuan_hoa_model(r["model"]) == muc_tieu
    ]
