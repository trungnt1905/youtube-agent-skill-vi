---
name: yt-edit
description: >-
  Turn a raw recording's transcript into an edit decision list - dead air,
  filler cues and retakes, with timecodes. Use for "edit this", "cut the
  dead space", "tighten this video", "I rambled", "cắt khoảng lặng",
  "dựng video", "lọc đoạn thừa", or any request to shorten footage from a transcript.
---

# yt-edit

Biến bản transcript có mốc thời gian thành danh sách cắt dựng (Edit Decision List - EDL). Tool in ra timecode cần cắt, bạn áp dụng vào phần mềm dựng (CapCut, Premiere, DaVinci...).

```powershell
python deadair.py transcript.srt              # hỗ trợ .srt, .vtt hoặc whisper .json
python deadair.py transcript.srt --floor 0.35 --json
```

*(Trên Windows nếu `python` chưa nhận PATH mới, dùng `"$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"`.)*

Chưa có file transcript? Hỏi người dùng hoặc hướng dẫn tạo trước bằng `whisper`, `faster-whisper` (với `--language vi` cho tiếng Việt), CapCut export `.srt`, hoặc tải file phụ đề tự động khi upload video ở chế độ Không công khai (Unlisted) trên YouTube. Không bao giờ tự đoán mốc thời gian.

## Những gì `deadair.py` tìm ra

- **DEAD** — Khoảng lặng dài hơn ngưỡng `--floor` (mặc định 0.45s), tự chừa lại một khoảng thở ở hai đầu để câu cắt không bị gấp/nghẹt tiếng.
- **FILLER** — Đoạn chỉ chứa từ đệm tiếng Việt hoặc tiếng Anh (`à`, `ờ`, `ừm`, `thì`, `kiểu`, `nói chung là`, `um`, `basically`...).
- **REPEAT** — Câu nói bị lặp/nói lại từ đầu (đã hỗ trợ tiếng Việt có dấu; tự bỏ qua câu đệm như "ừm/à" nằm giữa 2 lần quay lại).

## Giới hạn của công cụ

- Script **không chỉnh sửa file video/audio gốc**, và không biết bạn đang chèn B-roll hay quay màn hình im lặng.
- Tỷ lệ phần trăm cắt giảm ở cuối báo cáo là tỷ lệ của **thời lượng lời nói**, nếu video có đoạn demo im lặng dài thì phải đối chiếu lại với footage trước khi tin vào thời lượng đầu ra.

## Kết quả bàn giao

Trình bày bảng tóm tắt các điểm cắt (hoặc nhóm các đoạn cần cắt nhiều nhất trước), tổng thời gian rút gọn được, và lưu ý nếu có đoạn khoảng lặng dài có thể là demo màn hình.

## Cổng xác nhận

Không tự động sửa file media. Kết thúc với câu hỏi: **Bạn muốn giữ ngưỡng cắt này để áp dụng, hay chỉnh lại `--floor`?**
