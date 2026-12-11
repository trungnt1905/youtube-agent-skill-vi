---
name: yt-audit
description: >-
  Audit a YouTube channel end to end - packaging, consistency, the first
  fifteen seconds, and what to fix first. Use for "audit my channel", "why
  isn't my channel growing", "review my videos", "kiểm tra kênh",
  "tại sao kênh ít view", "đánh giá kênh youtube", or a pasted channel URL.
---

# yt-audit

Một bản đánh giá liệt kê 20 lỗi chỉ khiến người làm kênh bị ngợp và không sửa được cái nào. Bài audit này kết thúc bằng **MỘT điểm cần sửa quan trọng nhất**.

## Trước khi đánh giá

1. Đọc hồ sơ giọng nói theo thứ tự: `./voice.md` -> `~/.gemini/youtube/voice.md` -> `~/.claude/youtube/voice.md`. Nếu chưa có thông tin kênh, có thể hỏi xin URL kênh hoặc danh sách 10 video gần nhất (hoặc dùng `yt-dlp --flat-playlist -J` nếu người dùng đưa URL kênh công khai).
2. Không tự bịa số liệu hay nhận xét chung chung vô căn cứ.

## Thứ tự kiểm tra

1. **10 tiêu đề gần nhất, đặt cạnh nhau.** Nhìn giống như trang chủ kênh: các video có hứa những điều đủ khác nhau và rõ ràng không? Chạy thử qua `../yt-package/title.py`. Nếu 10 tiêu đề giống hệt một khuôn sáo, vấn đề nằm ở định dạng nội dung chứ không chỉ ở chữ.
2. **Thumbnail ở kích thước nhỏ (cỡ điện thoại).** Thu nhỏ lại để kiểm tra: chữ có đọc nổi không, chủ thể có tách nền không? Nếu 3+ thumbnail bị rối/mờ chữ ở cỡ nhỏ thì đó là việc phải sửa ngay.
3. **15 giây đầu của 3 video mới nhất.** Lấy transcript đoạn mở đầu chấm qua `../yt-script/hookscore.py`. Đây là nơi phần lớn kênh mới bị mất người xem.
4. **Nhịp độ đăng video.** Không phải đăng nhiều, mà là **ĐỀU ĐẶN**. Đăng 6 video trong 1 tuần rồi mất hút 1 tháng tệ hơn nhiều so với đều đặn 1 video mỗi tuần.
5. **Biểu đồ Retention (nếu có CSV).** Dùng quy trình của `/yt-retention`.

## Kết quả bàn giao (Tiếng Việt)

- **1 điểm nghẽn lớn nhất** được gọi tên rõ ràng, kèm việc cụ thể cần làm ngay trong tuần này.
- **3 điểm đang làm tốt** (phải cụ thể, không khen xã giao kiểu *"năng lượng bạn tốt"*).
- **Những thứ CHƯA NÊN làm lúc này** và lý do để tránh phân tâm.

Không mở đầu bằng lời khen giả tạo, và không kết thúc bằng danh sách 20 đầu việc.

## Cổng xác nhận

Không tự động chỉnh sửa kênh. Kết thúc với câu hỏi: **Bạn muốn bắt tay xử lý ngay điểm nghẽn này (ví dụ qua `/yt-package` hoặc `/yt-script`), hay muốn xem sâu thêm phần nào khác?**
