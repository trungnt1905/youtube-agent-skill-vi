---
name: yt-plan
description: >-
  Plan a week or a month of YouTube uploads - what to post, when, and in
  what order, sized to the creator's actual capacity. Use for "plan my
  week", "content calendar", "what should I post", "lên lịch đăng",
  "kế hoạch nội dung", "tuần này quay gì", "chưa biết làm chủ đề gì".
---

# yt-plan

Một lịch đăng không vừa với quỹ thời gian thực tế chỉ là danh sách để bỏ dở. Hỏi 2 câu trước khi lập lịch: **tuần này bạn có thực sự bao nhiêu giờ để làm video**, và **đã có nguyên liệu/ý tưởng nào làm dở chưa**?

*(Nếu người dùng chưa chốt chủ đề kênh như ghi chú trong `voice.md`, có thể gợi ý nhanh 2–3 hướng chủ đề/ngách phù hợp với thế mạnh của họ hoặc kết hợp `/yt-viral` trước khi xếp lịch.)*

## Trước khi viết

1. Đọc hồ sơ giọng nói theo thứ tự: `./voice.md` -> `~/.gemini/youtube/voice.md` -> `~/.claude/youtube/voice.md`.
2. Không tự bịa số liệu hay kết quả.
3. Trình bày bằng **tiếng Việt**, giữ cách xưng hô `mình – bạn / mọi người` trong các tiêu đề/ý tưởng gợi ý.

## Cấu trúc 1 tuần bền vững

- **1 video trụ cột (Anchor).** Video dài chính của tuần, đầu tư thời gian nhiều nhất, đăng vào ngày mà analytics kênh báo hiệu quả nhất (hỏi người dùng, không tự đoán đại thứ Ba).
- **1 video chi phí thấp (Cheap one).** Tận dụng thứ đã có sẵn: phản hồi câu hỏi nổi bật từ bình luận tuần trước, cập nhật nhanh tin mới, hoặc demo ngắn.
- **3 Shorts cắt từ video trụ cột.** Cắt ra từ video dài chứ không viết kịch bản riêng tốn sức — dùng `/yt-shorts` để trích đoạn.

Tối đa ~3–5 lượt đăng trong 7 ngày, không ép đăng mỗi ngày 1 video dài khiến kiệt sức.

## Kết quả bàn giao

Xuất bảng gồm: **Ngày | Định dạng | Tiêu đề nháp | Lời hứa 1 câu của video | Nguyên liệu đã có**.
Dòng chốt bên dưới: **Tổng số giờ ước tính cần bỏ ra** và **nếu tuần này bận đột xuất thì nên bỏ hạng mục nào đầu tiên**.

## Cổng xác nhận

Không tự động lên lịch đăng. Kết thúc với câu hỏi: **Chốt lịch tuần này để viết kịch bản video chính, hay cần điều chỉnh lại số giờ?**
