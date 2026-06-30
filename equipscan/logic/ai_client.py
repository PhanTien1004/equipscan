# logic/ai_client.py — Module gọi AI (Gemini) để nhận diện thiết bị từ ảnh.
# Tách riêng để: (1) đổi nhà cung cấp AI không ảnh hưởng phần khác;
#                (2) khi AI lỗi, trả về None để app cho NHẬP TAY (đúng MVP-Spec).

import os
import json
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

# Đọc khóa API từ file .env (ở thư mục gốc dự án, trên 2 cấp so với file này).
load_dotenv(Path(__file__).parent.parent / ".env")
API_KEY = os.getenv("GEMINI_API_KEY")

# Model miễn phí, đọc được ảnh (đã kiểm tra chạy được với khóa hiện tại).
MODEL = "gemini-2.5-flash"

# Câu lệnh yêu cầu AI trả về JSON đúng các trường ta cần.
LOI_NHAC = (
    "Đây là ảnh nhãn một thiết bị điện công nghiệp đã qua sử dụng. "
    "Hãy đọc nhãn và trả về JSON với các khóa: "
    '"hang" (hãng/nhà sản xuất), "model" (mã model), '
    '"nhom" (chọn 1 trong: MCCB, MCB, ACB, Contactor, Relay, Timer, Inverter, '
    "Servo, PLC, HMI, Nguồn Switching, Cầu chì, Cảm biến, Biến tần, Động cơ điện, Khác), "
    '"thong_so" (thông số chính nếu đọc được), "datasheet_link" (để "" nếu không chắc). '
    "Trường nào không đọc được thì để chuỗi rỗng. Chỉ trả JSON, không giải thích."
)


def _lay_client():
    """Tạo client Gemini nếu có khóa hợp lệ; ngược lại trả None."""
    if not API_KEY or API_KEY == "PASTE_KEY_HERE":
        return None
    return genai.Client(api_key=API_KEY)


def nhan_dien(anh_bytes: bytes, mime_type: str = "image/jpeg"):
    """Gửi ảnh cho Gemini, trả về dict {hang, model, nhom, thong_so, datasheet_link}.

    Trả về None nếu lỗi (mất mạng / hết hạn mức / khóa sai / đọc không ra)
    -> khi đó app sẽ để người dùng nhập tay (đúng tinh thần MVP-Spec & GT2).
    """
    client = _lay_client()
    if client is None:
        return None
    try:
        resp = client.models.generate_content(
            model=MODEL,
            contents=[
                types.Part.from_bytes(data=anh_bytes, mime_type=mime_type),
                LOI_NHAC,
            ],
            config=types.GenerateContentConfig(response_mime_type="application/json"),
        )
        text = (resp.text or "").strip()
        # An toàn: lấy đúng phần từ '{' đầu tiên tới '}' cuối cùng rồi phân tích.
        i, j = text.find("{"), text.rfind("}")
        if i == -1 or j == -1:
            return None
        return json.loads(text[i:j + 1])
    except Exception:
        # Mọi lỗi đều "nuốt" và trả None để app không bị treo.
        return None
