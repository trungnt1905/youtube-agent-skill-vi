---
name: yt-script
description: >-
  Write a YouTube video script from a raw idea - hook options off 21
  formulas, scored, then the full spoken script with the retention beats
  marked. Use whenever the user wants a video script, a hook, an opening
  line, "viết kịch bản", "viết script", "mở đầu video", "nên nói gì",
  "what should I say", or is about to record and does not have the first
  fifteen seconds yet.
---

# yt-script

Biến 1 ý tưởng thô thành kịch bản YouTube khiến người xem coi đến hết video.

Hai công cụ nằm cùng thư mục với skill này (`hooks.json` và `hookscore.py`). **Bắt buộc chạy `hookscore.py` để chấm điểm**, không đoán mò bằng mắt.

```powershell
python hookscore.py hooks.txt              # xếp hạng nhiều phương án hook
python hookscore.py --hook "một câu hook"  # chấm điểm 1 hook
```

*(Trên Windows nếu `python` chưa nhận PATH mới, dùng `"$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"`.)*

## Trước khi viết

1. Đọc hồ sơ giọng nói theo thứ tự ưu tiên: `./voice.md` (trong workspace) -> `~/.gemini/youtube/voice.md` -> `~/.claude/youtube/voice.md`. Nếu file chưa có chủ đề/giọng mẫu và người dùng đã có video cũ, hỏi xin **3 video/transcript** để suy ra giọng nói thật. Nếu người dùng chưa từng quay video, giữ xưng hô mặc định trong `voice.md` (xưng **mình** – gọi **bạn / mọi người**) với văn nói tiếng Việt tự nhiên.
2. **Không bao giờ tự bịa số liệu, kết quả hoặc nguồn trích dẫn.** Nếu cần một con số cụ thể để câu hook mạnh hơn mà chưa có, hãy hỏi người dùng hoặc viết câu không cần con số đó.
3. Mặc định viết bằng **tiếng Việt** khi người dùng trao đổi bằng tiếng Việt (trừ khi được yêu cầu ngôn ngữ khác).

## Cấu trúc kịch bản

**15 giây đầu tiên quyết định toàn bộ video.** Nó phải làm được 3 việc, nếu không video sẽ tụt view ngay đầu: xác nhận đúng lời hứa ở tiêu đề, mở ra một câu hỏi/khoảng trống tò mò khiến người xem muốn biết đáp án, và chứng minh video có giá trị thật.

1. **Hook (0:00–0:15).** Viết **5 phương án hook** dựa trên [21 công thức](hooks.json), ghi ra file tạm (hoặc truyền `--hook`) để chạy qua `hookscore.py`, giữ lại **2 hook điểm cao nhất** và trình bày cả 2 kèm bảng điểm. Không bao giờ chỉ đưa 1 hook.
2. **Câu chuyển (0:15–0:45).** Nói thẳng trong 1 câu video này sẽ làm gì, rồi bắt đầu làm luôn. **Cấm** intro kênh dài dòng, cấm *"xin chào mọi người đã quay trở lại"*, cấm *"trước khi bắt đầu hãy like và subscribe"*. Đây là nguyên nhân số 1 gây tụt view ở mốc 0:30.
3. **Thân bài.** Mỗi nhịp (beat) truyền tải đúng 1 ý. Mỗi nhịp phải ghi kèm phần hình ảnh/màn hình `[ON SCREEN: ...]` — nói suông không có gì để nhìn thì chẳng khác gì podcast.
4. **Trả lời / Payoff.** Giao đúng thứ mà hook đã hứa, nói rõ ràng khi đưa ra (VD: *"Đây là toàn bộ file/cách làm mình vừa nhắc..."*).
5. **Kết video.** Chỉ **1 lời kêu gọi hành động (CTA)** duy nhất (hoặc gợi ý video tiếp theo liên quan), không xin 3 thứ cùng lúc.

## Kết quả bàn giao

- 2 hook tốt nhất kèm bảng điểm từ `hookscore.py`
- Kịch bản chi tiết từng nhịp, có `[ON SCREEN: ...]` ở mọi nhịp
- Ước lượng thời lượng đọc (tính theo nhịp nói tiếng Việt ~150–170 âm tiết/phút, hoặc ~150 từ/phút nếu là tiếng Anh)
- 1 dòng giải thích hook thắng cuộc dùng công thức nào và vì sao hợp với ý tưởng này

## Cổng xác nhận

Không tự động đăng bất cứ thứ gì. Kết thúc bằng một block để người dùng copy dùng ngay và câu hỏi cuối: **Chốt dùng bản này, hay cần chỉnh sửa gì thêm?**
