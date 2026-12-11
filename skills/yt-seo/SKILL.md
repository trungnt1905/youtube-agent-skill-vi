---
name: yt-seo
description: >-
  Write the description, tags and search-facing text for a YouTube video,
  aimed at the query a real person types. Use for "write my description",
  "tags", "SEO", "viết mô tả youtube", "tối ưu tìm kiếm", "thẻ tag",
  "help this video get found", "nobody is finding this".
---

# yt-seo

Tìm kiếm (Search) kém quan trọng hơn Đóng gói (Title + Thumbnail) đối với video giải trí/xu hướng, nhưng lại rất giá trị với video hướng dẫn tìm kiếm lâu dài (evergreen). Nếu video nhắm vào trang chủ/người đăng ký sẵn, hãy nói thẳng và khuyên người dùng đầu tư thời gian vào `/yt-package` thay vì cày SEO.

## Trước khi viết

1. Đọc hồ sơ giọng nói theo thứ tự: `./voice.md` -> `~/.gemini/youtube/voice.md` -> `~/.claude/youtube/voice.md`.
2. Không tự bịa số liệu hoặc cam kết kết quả.
3. Viết toàn bộ mô tả và từ khóa bằng **tiếng Việt tự nhiên** đúng kiểu người Việt thực sự gõ vào thanh tìm kiếm YouTube (kèm từ khóa tiếng Anh chuyên ngành nếu người dùng Việt hay tìm song ngữ).

## Cấu trúc Mô tả (Description)

- **2 dòng đầu tiên là quan trọng nhất.** Đây là phần hiện trước nút *"...xem thêm"* và xuất hiện trên kết quả tìm kiếm. Nói rõ video này giải quyết được gì bằng chính những từ khóa người xem hay gõ.
- Tiếp theo là link tài nguyên / file đính kèm (nếu có) để người xem thấy ngay không cần cuộn.
- Tiếp theo là Chapters (dùng `/yt-chapters` để tạo).
- Cuối cùng là phần tóm tắt chi tiết: video nói về gì, dành cho ai, cần chuẩn bị gì trước.

## Sự thật về Tags

Thẻ Tags hiện tại chỉ là tín hiệu rất phụ trên YouTube. Chỉ dùng Tags để tránh nhầm lẫn chính tả, tên công cụ, viết tắt không dấu/có dấu mà người Việt hay gõ (tối đa **10–15 tag** là đủ). Tuyệt đối không nhồi nhét từ khóa không liên quan.

## Bài test Truy vấn (Query test)

Trước khi bàn giao, liệt kê **3 cụm từ khóa tìm kiếm thực tế** mà video này cần thắng, và kiểm tra xem **Tiêu đề + 2 dòng đầu mô tả** đã chứa tự nhiên các từ đó chưa. Nếu chưa, phải sửa lại Tiêu đề/2 dòng đầu trước khi chốt.

## Cổng xác nhận

Không tự động đăng. Xuất thành block sẵn sàng copy dán vào YouTube Studio và hỏi ở cuối: **Chốt bản mô tả & tag này, hay cần thêm link/chỉnh sửa gì nữa?**
