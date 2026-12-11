---
name: yt-package
description: >-
  Write and lint the title and thumbnail for a YouTube video as one pairing,
  checking truncation, duplication and vagueness before publish. Use for
  "title ideas", "what should I call this", "thumbnail text", "my CTR is
  bad", "đặt tiêu đề", "làm thumbnail", "tăng CTR", packaging, or any request
  to rename or repackage an existing video.
---

# yt-package

Tiêu đề (Title) và Thumbnail là **MỘT cặp thống nhất**. Viết tách rời là lý do khiến phần lớn video thất bại: chữ trên thumbnail lặp lại y hệt tiêu đề, lãng phí mất một nửa diện tích thu hút cú click.

```powershell
python title.py --title "..." --thumb "CHỮ TRÊN ẢNH"
python title.py titles.txt --thumb "CHỮ TRÊN ẢNH"   # kiểm tra danh sách, xếp hạng
```

*(Trên Windows nếu `python` chưa nhận PATH mới, dùng `"$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"`.)*

## Trước khi viết

1. Đọc hồ sơ giọng nói theo thứ tự: `./voice.md` -> `~/.gemini/youtube/voice.md` -> `~/.claude/youtube/voice.md`.
2. **Không bao giờ tự bịa số liệu, kết quả hoặc nguồn.** Nếu cần con số cụ thể mà chưa có, hãy hỏi người dùng hoặc viết phương án không cần bịa số.
3. Mặc định dùng tiếng Việt tự nhiên (xưng `mình – bạn / mọi người` nếu có xưng hô trong tiêu đề) khi người dùng làm kênh tiếng Việt.

## Quy tắc `title.py` kiểm tra

- **60 ký tự** là ngưỡng bị cắt trên tìm kiếm máy tính, **40 ký tự** là ngưỡng bị cắt trên trang chủ điện thoại. Cắt trên máy tính mất phần đuôi, cắt trên điện thoại có thể mất luôn chủ ngữ chính.
- **Thumbnail không được lặp lại từ ngữ của tiêu đề.** Dùng chữ khác nhau nhưng cùng trỏ về 1 lời hứa.
- **Tối đa 3–4 từ ngắn trên thumbnail.** Ở kích thước feed điện thoại, viết dài hơn sẽ thành một vệt chữ nhỏ khó đọc.
- **1 con số, 1 tên riêng hoặc 1 mốc thời gian** luôn thắng mọi tính từ sáo rỗng ("siêu đỉnh", "tuyệt vời", "bí mật"...).
- **Tối đa 2 từ VIẾT HOA TOÀN BỘ** trong tiêu đề để tránh cảm giác spam.

## Viết 10, giữ lại 3

Tạo 10 phương án tiêu đề + gợi ý chữ thumbnail, chạy toàn bộ qua `title.py`, trình bày cho người dùng **3 phương án điểm cao nhất** kèm điểm số và lỗi cụ thể (nếu có) của từng cái. Với phương án tốt nhất, viết luôn **Thumbnail Brief** gồm:
- Biểu cảm / chủ thể chính
- Bố cục khung hình (framing)
- 2–4 từ chữ đặt trên ảnh
- Cách xử lý nền để giữ độ tương phản rõ nét khi thu nhỏ trên điện thoại

## Cổng xác nhận

Không tự động đăng. Kết thúc bằng một block để người dùng copy và câu hỏi cuối: **Chốt dùng phương án nào, hay muốn đổi hướng khác?**
