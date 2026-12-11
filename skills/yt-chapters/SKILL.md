---
name: yt-chapters
description: >-
  Write YouTube chapters from a transcript, validated against YouTube's own
  rules so they actually render. Use for "add chapters", "timestamps",
  "break this video into sections", "chia chapter", "tạo mốc thời gian",
  "tạo mục lục video".
---

# yt-chapters

Tạo danh sách chapter (mốc thời gian) từ file transcript và kiểm tra đúng luật hiển thị của YouTube.

```powershell
python chapters.py transcript.srt --target 8
```

*(Trên Windows nếu `python` chưa nhận PATH mới, dùng `"$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"`.)*

## Quy tắc bắt buộc của YouTube

Nếu danh sách chapter vi phạm dù chỉ 1 điều sau, YouTube sẽ im lặng không hiển thị thanh chapter (chỉ hiện như chữ bình thường trong mô tả):

- Mốc đầu tiên **bắt buộc là `00:00`** (hoặc `0:00`).
- Phải có **ít nhất 3 chapter**.
- Mỗi chapter phải dài **tối thiểu 10 giây**.

`chapters.py` tự động kiểm tra cả 3 điều kiện này và báo nếu không hợp lệ.

## Đặt lại tiêu đề từng chapter

`chapters.py` rất tốt ở việc tìm **ranh giới chuyển ý** (dựa vào khoảng nghỉ giữa các đoạn và sự thay đổi từ khóa — đã hỗ trợ tiếng Việt có dấu). Tuy nhiên tên chapter do script xuất ra chỉ là từ khóa nháp. Hãy viết lại từng dòng thành **tiêu đề tiếng Việt ngắn gọn (3–6 từ)** nêu đúng giá trị/lời hứa của đoạn đó theo giọng văn trong `voice.md` (đọc `./voice.md` -> `~/.gemini/youtube/voice.md` -> `~/.claude/youtube/voice.md`).

Mẹo chẩn đoán giữ chân người xem: Nếu một đoạn không thể đặt tên gọn trong 5–6 từ, thường là nó đang gộp 2 ý hoặc bị lan man.

## Cổng xác nhận

Không tự động đăng. Kết thúc bằng block mốc thời gian sẵn sàng để copy dán vào phần Mô tả YouTube, và câu hỏi: **Chốt danh sách chapter này, hay cần gộp/tách lại đoạn nào?**
