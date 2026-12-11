---
name: yt-viral
description: >-
  Find what is actually working in the user's niche on YouTube and rank it
  by how far each video beat its own channel, then name the formula. Use for
  "what's working right now", "find viral videos in my niche", "why did this
  blow up", "tìm video viral", "nghiên cứu đối thủ", "chủ đề nào đang lên",
  competitor research, or a swipe file.
---

# yt-viral

Lượt xem thô chỉ xếp hạng độ lớn của kênh, không xếp hạng độ hay của ý tưởng. Skill này xếp hạng dựa trên **hệ số vượt mức trung vị (median) của chính kênh đó** — tức một video 50k view trên kênh thường xuyên 5k view (10x) đáng học hơn nhiều so với video 200k view trên kênh 1M sub.

```powershell
python swipe.py collected.json --min 2.0
```

*(Trên Windows nếu `python` chưa nhận PATH mới, dùng `"$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"`.)*

## Thu thập dữ liệu đầu vào

Cần ít nhất **4 video mỗi kênh** thì số trung vị (median) mới có ý nghĩa (tool sẽ tự bỏ qua kênh có dưới 4 video và báo rõ). Có thể thu thập dữ liệu công khai bằng `yt-dlp` đã cài trên máy (hoặc người dùng tự copy danh sách):

```powershell
yt-dlp --flat-playlist -J "https://www.youtube.com/@TenKenh/videos"
```

*(Trên Windows nếu `yt-dlp` chưa nhận PATH mới, dùng `"$env:LOCALAPPDATA\Microsoft\WinGet\Packages\yt-dlp.yt-dlp_Microsoft.Winget.Source_8wekyb3d8bbwe\yt-dlp.exe"`.)*

Định dạng `collected.json` cho `swipe.py`:

```json
[{"channel":"...","title":"...","views":412000,"url":"...","duration":613}]
```

**Chỉ đọc dữ liệu công khai, không đăng nhập tài khoản YouTube cá nhân.**

## Đọc kết quả

- **Hệ số multiple (x)** là tín hiệu thật.
- Nhãn công thức từ `swipe.py` là nhận xét về **câu chữ trên TIÊU ĐỀ** đối chiếu với [21 công thức](../yt-script/hooks.json) — phải nói rõ điều này không đồng nghĩa đó là lý do duy nhất giúp video viral.
- Bàn giao bằng tiếng Việt: Top 5 video vượt chuẩn kèm hệ số `x`, công thức tiêu đề, **1 điểm chung về cấu trúc** giữa chúng, và gợi ý thẳng thắn video nào trong số đó người dùng có thể làm lại ngay tuần này theo giọng văn trong `voice.md`.

## Cổng xác nhận

Không tự động đăng hoặc tạo dự án. Kết thúc bằng câu hỏi: **Chốt chọn ý tưởng nào để viết kịch bản/đóng gói, hay cần quét thêm kênh khác?**
