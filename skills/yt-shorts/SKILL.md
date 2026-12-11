---
name: yt-shorts
description: >-
  Find the Shorts hiding inside a long video and write them, using the
  transcript to pick self-contained moments. Use for "cut this into shorts",
  "clip this", "repurpose this video", "cắt shorts", "làm video ngắn",
  "trích đoạn shorts".
---

# yt-shorts

Một video Shorts cắt từ video dài không phải là "đoạn hay nhất", mà là **một đoạn đứng độc lập vẫn hiểu trọn vẹn** mà không cần xem phần trước đó.

## Cách chọn đoạn từ transcript

Đọc file transcript (`.srt`, `.vtt`, hoặc text) và tìm các đoạn dài **20–55 giây** thỏa mãn cả 3 điều kiện:

1. **Mở đầu bằng một ý trọn vẹn.** Nếu câu đầu tiên cần phải xem phút trước đó mới hiểu "cái này" là gì thì loại ngay.
2. **Có điểm lật / nút thắt (turn).** Có một nhận định/vấn đề, sau đó có ví dụ hoặc bằng chứng lật lại/chứng minh nó.
3. **Kết thúc dứt khoát.** Dừng ở một câu chốt gọn, không bị bỏ lửng.

Xếp hạng và đưa ra **Top 5 đoạn tiềm năng** kèm timecode và câu mở đầu gốc để người dùng chọn/loại nhanh mà không cần đọc lại cả transcript.

## Viết lại cho từng Short được chọn

- **Viết MỚI hoàn toàn câu đầu tiên (Hook).** Câu gốc trong video dài thường thiếu ngữ cảnh cho người lướt Shorts. Viết câu hook mới bằng tiếng Việt theo `voice.md` (xưng `mình – bạn / mọi người`) và **chạy kiểm tra qua `../yt-script/hookscore.py`** (`python ../yt-script/hookscore.py --hook "..."`).
- **Chữ hiển thị trên màn hình 2 giây đầu (On-screen text):** Ngắn gọn (3–5 từ), khác câu nói miệng để tăng chú ý.
- **Điểm nối vòng lặp (Loop point):** Câu cuối có thể nối mượt về câu đầu nếu phù hợp.
- **Lưu ý khung hình dọc 9:16:** Nhắc phần nào trên khung hình ngang 16:9 có nguy cơ bị cắt mất (ví dụ chữ nhỏ ở góc màn hình).

## Cổng xác nhận

Không tự động cắt ghép media. Kết thúc với câu hỏi: **Bạn chọn trích đoạn nào để chốt bản dựng, hay muốn tìm thêm đoạn khác?**
