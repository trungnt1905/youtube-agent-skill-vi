---
name: yt-retention
description: >-
  Read a YouTube Studio audience-retention export and find where viewers
  actually leave, then say what to change. Use for "why do people stop
  watching", "my retention is bad", "tụt view", "giữ chân người xem",
  "đọc biểu đồ retention", a pasted retention chart or CSV, or "fix my pacing".
---

# yt-retention

Biểu đồ Audience Retention là phản hồi trung thực nhất mà YouTube cho bạn, nhưng rất ít người tải CSV về đọc kỹ.

```powershell
python retention.py retention.csv --duration 600
python retention.py retention.csv --transcript transcript.srt --duration 600
```

*(Trên Windows nếu `python` chưa nhận PATH mới, dùng `"$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"`.)*

Cách lấy file từ YouTube Studio: **YouTube Studio -> chọn Video -> Số liệu phân tích (Analytics) -> Mức độ tương tác (Engagement) -> biểu đồ Giữ chân người xem (Audience retention) -> biểu tượng tải xuống -> CSV**.

## Ba vấn đề khác nhau (với 3 cách sửa khác nhau)

- **HOOK LEAK (Tụt đầu video)** — Lượng người xem rơi rụng trong 30 giây đầu. Dưới 25% là khỏe. Đây luôn là thứ ưu tiên sửa đầu tiên, và nguyên nhân nằm ở **15 giây mở đầu kịch bản**, không phải do cắt dựng.
- **CLIFFS (Vách đá tụt đột ngột)** — Những cú rơi thẳng đứng tại 1 thời điểm cụ thể: chuyển chủ đề không báo trước, đọc tài trợ dài, hoặc giải thích lê thê. Khi truyền thêm `--transcript`, tool sẽ in ra đúng câu bạn đang nói lúc người xem thoát.
- **SLIDE (Trượt dốc đều ở giữa)** — Tụt từ từ xuyên suốt đoạn giữa. Lỗi này thuộc về **nhịp độ (pacing)**; cách sửa là cắt gọn khi dựng, không phải viết lại ý.

## Kết quả bàn giao

Chỉ ra **1 lỗ hổng lớn nhất duy nhất** và **1 hành động sửa cụ thể** cho video tiếp theo (không liệt kê 5 thứ gây loãng). Nếu người dùng hỏi thêm mới liệt kê các điểm phụ. Nếu Hook leak khỏe (< 25%) và đường giữ chân phẳng đẹp mà video vẫn ít view, nói thẳng vấn đề nằm ở **đóng gói (Tiêu đề + Thumbnail)** và chuyển sang `/yt-package`.

## Cổng xác nhận

Không tự động thay đổi video. Trình bày bằng tiếng Việt rõ ràng và kết thúc bằng câu hỏi: **Bạn muốn sửa đoạn này cho video tới, hay xem thêm chi tiết các mốc tụt phụ?**
