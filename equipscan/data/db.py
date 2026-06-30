# data/db.py — Lớp DỮ LIỆU: đọc/ghi cơ sở dữ liệu SQLite cho EquipScan.
# Tách riêng khỏi giao diện (app.py) để sau này đổi giao diện
# mà không phải viết lại phần lưu trữ (đúng kiến trúc ở Tech-Setup).

import sqlite3
from pathlib import Path

# Đường dẫn file CSDL: đặt ngay trong thư mục data/, cạnh file này.
DUONG_DAN_DB = Path(__file__).parent / "equipscan.db"


def lay_ket_noi():
    """Mở một kết nối tới cơ sở dữ liệu SQLite."""
    return sqlite3.connect(DUONG_DAN_DB)


def khoi_tao_db():
    """Tạo bảng lan_dinh_gia nếu chưa có. Gọi nhiều lần vẫn an toàn."""
    conn = lay_ket_noi()
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS lan_dinh_gia (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                ngay_gio        TEXT DEFAULT CURRENT_TIMESTAMP,
                duong_dan_anh   TEXT,
                nhom_thiet_bi   TEXT,
                hang            TEXT,
                model           TEXT,
                tinh_trang      TEXT,
                thong_so        TEXT,
                datasheet_link  TEXT,
                gia_chot        INTEGER,
                ghi_chu         TEXT
            )
            """
        )
        conn.commit()
    finally:
        conn.close()


def them_lan_dinh_gia(du_lieu: dict):
    """Thêm MỘT lần định giá mới vào bảng. Cột ngay_gio tự điền thời gian hiện tại."""
    conn = lay_ket_noi()
    try:
        conn.execute(
            """
            INSERT INTO lan_dinh_gia
                (duong_dan_anh, nhom_thiet_bi, hang, model, tinh_trang,
                 thong_so, datasheet_link, gia_chot, ghi_chu)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                du_lieu.get("duong_dan_anh", ""),
                du_lieu.get("nhom_thiet_bi", ""),
                du_lieu.get("hang", ""),
                du_lieu.get("model", ""),
                du_lieu.get("tinh_trang", ""),
                du_lieu.get("thong_so", ""),
                du_lieu.get("datasheet_link", ""),
                du_lieu.get("gia_chot", 0),
                du_lieu.get("ghi_chu", ""),
            ),
        )
        conn.commit()
    finally:
        conn.close()


def lay_tat_ca() -> list:
    """Lấy TẤT CẢ lần định giá, mới nhất lên đầu. Trả về danh sách các dict."""
    conn = lay_ket_noi()
    try:
        conn.row_factory = sqlite3.Row    # cho phép truy cập cột theo TÊN
        rows = conn.execute(
            "SELECT * FROM lan_dinh_gia ORDER BY id DESC"
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def lay_theo_id(ban_ghi_id: int):
    """Lấy MỘT bản ghi theo id. Trả về dict, hoặc None nếu không có."""
    conn = lay_ket_noi()
    try:
        conn.row_factory = sqlite3.Row
        row = conn.execute(
            "SELECT * FROM lan_dinh_gia WHERE id = ?", (ban_ghi_id,)
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def cap_nhat_lan_dinh_gia(ban_ghi_id: int, du_lieu: dict):
    """Cập nhật MỘT bản ghi đã có theo id (không đổi id và ngay_gio)."""
    conn = lay_ket_noi()
    try:
        conn.execute(
            """
            UPDATE lan_dinh_gia
            SET nhom_thiet_bi=?, hang=?, model=?, tinh_trang=?, thong_so=?,
                datasheet_link=?, gia_chot=?, ghi_chu=?
            WHERE id=?
            """,
            (
                du_lieu.get("nhom_thiet_bi", ""),
                du_lieu.get("hang", ""),
                du_lieu.get("model", ""),
                du_lieu.get("tinh_trang", ""),
                du_lieu.get("thong_so", ""),
                du_lieu.get("datasheet_link", ""),
                du_lieu.get("gia_chot", 0),
                du_lieu.get("ghi_chu", ""),
                ban_ghi_id,
            ),
        )
        conn.commit()
    finally:
        conn.close()
