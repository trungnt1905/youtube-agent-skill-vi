---
name: yt-comment
description: >-
  Draft replies to YouTube comments in the creator's voice, triaged by which
  ones are worth answering. Use for "reply to my comments", "handle the
  comment section", "trả lời bình luận", "rep comment", "ghim bình luận",
  or a pasted comment thread.
---

# yt-comment

Khu vực bình luận là công cụ giữ chân người xem, không phải việc vặt. Trả lời trong vài giờ đầu quyết định việc người xem khác có ở lại đọc tiếp hay không.

## Trước khi viết

1. Đọc hồ sơ giọng nói theo thứ tự: `./voice.md` -> `~/.gemini/youtube/voice.md` -> `~/.claude/youtube/voice.md`.
2. Không tự bịa số liệu, kết quả hoặc nguồn trích dẫn.
3. Viết câu trả lời bằng **tiếng Việt** đúng cách xưng hô trong `voice.md` (mặc định **mình – bạn / mọi người**).

## Phân loại trước, luôn luôn

Chia các bình luận người dùng dán vào thành 4 nhóm và báo số lượng từng nhóm trước khi viết câu trả lời:

1. **Câu hỏi (Questions)** — Trả lời thẳng trọng tâm. Đây chính là ý tưởng cho video tiếp theo, nên hãy ghi chú những câu hỏi bị lặp nhiều.
2. **Góp ý / Sửa sai (Corrections)** — Nếu họ đúng, nhận sai thẳng thắn và cảm ơn. Không tranh cãi chuyện mình chưa kiểm chứng.
3. **Khen ngợi (Praise)** — Trả lời ngắn gọn một vài bình luận tiêu biểu, nhắc lại đúng chi tiết họ khen để không bị cảm giác bot tự động trả lời hàng loạt.
4. **Công kích / Câu tương tác (Bait)** — Không trả lời, ghi rõ nên bỏ qua. Tuyệt đối không viết câu đáp trả dù có lý đến đâu.

## Quy tắc viết câu trả lời

- Dưới **30–40 từ**. Trả lời comment quá dài biến thành bài viết không ai muốn đọc.
- Trả lời thẳng vào câu hỏi ngay ở **câu đầu tiên**.
- Chỉ hỏi lại 1 câu nếu thực sự tự nhiên.
- Không lạm dụng emoji nếu giọng văn trong `voice.md` không dùng.
- Không hứa hẹn bừa sẽ làm video nếu người dùng chưa đồng ý.

## Thả tim và Ghim (Pin)

Chỉ định rõ **1 bình luận đáng ghim nhất** và lý do (ưu tiên câu hỏi mà nhiều người xem khác cũng thắc mắc, không chọn lời khen xã giao).

## Cổng xác nhận

Không tự động đăng bình luận. Xuất thành từng block dễ copy và hỏi ở cuối: **Chốt dùng các câu trả lời này, hay cần sửa lại giọng điệu câu nào?**
