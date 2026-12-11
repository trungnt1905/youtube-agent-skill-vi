# YouTube Agent Skill (Phiên bản Tiếng Việt cho Antigravity)

Bộ **11 skill AI** và **6 công cụ Python 3 chạy local** giúp bạn vận hành trọn vẹn quy trình làm kênh YouTube tiếng Việt: từ nghiên cứu ý tưởng đang viral trong ngách, viết kịch bản 15 giây đầu có chấm điểm, đóng gói tiêu đề + thumbnail, lọc đoạn thừa khi dựng, tạo chapter, SEO, cắt Shorts, đến trả lời bình luận và đọc biểu đồ giữ chân người xem (retention).

- **Miễn phí, mã nguồn mở (MIT), chạy hoàn toàn trên máy:** 6 script Python chỉ dùng thư viện chuẩn Python 3, không cần `pip install`, không cần API key ngoài, không tốn token AI cho phần tính toán/chấm điểm.
- **Không tự động đăng bài:** AI chỉ viết nháp và phân tích số liệu; mọi thao tác xuất bản đều do bạn tự duyệt và copy sang YouTube Studio.

---

## 1. Cấu trúc hệ thống đã cài đặt

* **11 Skill hướng dẫn quy trình (`SKILL.md`):** nằm trong [`skills/`](skills/) (và đã cài thành plugin toàn cục cho Antigravity tại `~/.gemini/config/plugins/youtube-agent/`).
* **6 Script Python hỗ trợ tiếng Việt:**
  * [`skills/yt-script/hookscore.py`](skills/yt-script/hookscore.py) — Chấm điểm hook mở đầu (5 tiêu chí + phân loại theo 21 công thức trong [`hooks.json`](skills/yt-script/hooks.json)).
  * [`skills/yt-package/title.py`](skills/yt-package/title.py) — Kiểm tra cặp Tiêu đề & chữ trên Thumbnail (ngưỡng cắt chữ mobile 40 / desktop 60 ký tự, từ mơ hồ, trùng chữ).
  * [`skills/yt-edit/deadair.py`](skills/yt-edit/deadair.py) — Đọc file `.srt` / `.vtt` / Whisper `.json` để xuất danh sách timecode khoảng lặng (`DEAD`), từ đệm (`FILLER`) và câu nói lặp (`REPEAT`).
  * [`skills/yt-chapters/chapters.py`](skills/yt-chapters/chapters.py) — Gợi ý và kiểm tra chapter theo luật hiển thị của YouTube (`00:00`, tối thiểu 3 mốc, mỗi mốc ≥ 10 giây).
  * [`skills/yt-retention/retention.py`](skills/yt-retention/retention.py) — Đọc file CSV Audience Retention tải từ YouTube Studio (kèm `.srt` nếu có) để chỉ ra điểm rơi view.
  * [`skills/yt-viral/swipe.py`](skills/yt-viral/swipe.py) — Xếp hạng video bùng nổ dựa trên hệ số vượt mức trung vị (median) của chính kênh đó.
* **Hồ sơ giọng nói:** [`voice.md`](voice.md) (mẫu gốc ở [`templates/voice.md`](templates/voice.md), bản dùng chung toàn máy ở `~/.gemini/youtube/voice.md`).

> **Lưu ý nhanh trên Windows:** Nếu bạn vừa mới cài Python 3.12 / `yt-dlp` mà cửa sổ Antigravity/terminal hiện tại chưa nạp `PATH` mới, hãy khởi động lại Antigravity một lần hoặc để agent tự gọi trực tiếp đường dẫn cài đặt đã ghi sẵn trong plugin.

---

## 2. Quy trình từng bước: Từ lúc có chủ đề kênh đến khi ra 1 video hoàn chỉnh

Giả sử bạn **đã chọn được chủ đề kênh** (ví dụ: *chia sẻ cách dùng AI cho người đi làm văn phòng*, *review đồ công nghệ*, *tài chính cá nhân*, *lập trình*...). Bạn hãy đi lần lượt theo **7 bước** dưới đây ngay trong khung chat Antigravity.

### Bước 0: Khai báo chủ đề & giọng văn vào `voice.md` (làm 1 lần đầu)

`voice.md` là file quan trọng nhất vì 6/11 skill sẽ đọc nó để viết đúng chất giọng của bạn (mặc định đang đặt xưng **mình – bạn / mọi người**).

**Cách làm:** Mở chat Antigravity và nhắn:
> *"Cập nhật file `voice.md` giúp mình: chủ đề kênh của mình là [tên chủ đề], đối tượng xem chính là [mô tả 1 người xem cụ thể, VD: nhân viên văn phòng mới tìm hiểu AI]. Phong cách nói chuyện [gần gũi / thực tế / thẳng thắn], xưng mình - bạn / mọi người."*

*(Nếu bạn từng quay 1–3 video trước đó, hãy dán thêm transcript vào và bảo AI tự rút ra văn phong cho `voice.md`.)*

---

### Bước 1: Tìm góc khai thác đang hút view & chốt ý tưởng (`/yt-viral` + `/yt-plan`)

Đừng quay theo cảm tính khi chưa biết khán giả trong ngách đang bấm vào kiểu tiêu đề nào.

1. Gửi cho Antigravity **3–5 kênh YouTube cùng chủ đề** (hoặc danh sách video của họ):
   > *"Dùng skill `yt-viral` thu thập dữ liệu công khai từ các kênh [link kênh 1, link kênh 2...] bằng `yt-dlp`, chạy `swipe.py` để tìm các video vượt chuẩn trong ngách và gợi ý cho mình 1 ý tưởng khả thi nhất tuần này."*
2. Nếu muốn lên lịch đều đặn theo quỹ thời gian rảnh:
   > *"Dùng `yt-plan`: tuần này mình có [số giờ, VD: 6 tiếng], hãy xếp lịch gồm 1 video dài chính và các video phụ/Shorts."*

**Kết quả nhận được:** Danh sách ý tưởng đã chứng minh có nhu cầu thực tế kèm lịch thực hiện vừa sức.

---

### Bước 2: Đóng gói Tiêu đề & Thumbnail TRƯỚC khi viết kịch bản (`/yt-package`)

Nghe có vẻ ngược, nhưng chốt Tiêu đề và Thumbnail trước giúp bạn biết chính xác **lời hứa** của video là gì để viết 15 giây mở đầu khớp 100%, tránh bị người xem thoát ngay lúc mới bấm vào.

**Nhắn trong Antigravity:**
> *"Dùng `yt-package` viết 10 phương án tiêu đề và chữ trên thumbnail cho ý tưởng: [tên ý tưởng bạn vừa chọn]. Chạy qua `title.py` và chọn ra 3 cặp tốt nhất."*

**Kết quả nhận được:**
* 3 cặp Tiêu đề + chữ Thumbnail (2–4 từ trên ảnh, không lặp lại chữ của tiêu đề, kiểm tra cắt chữ ở mốc 40 ký tự mobile và 60 ký tự desktop).
* **Thumbnail Brief** chi tiết: biểu cảm, bố cục khung hình và độ tương phản nền.

---

### Bước 3: Viết kịch bản & chấm điểm 15 giây đầu (`/yt-script`)

Khi đã chốt tiêu đề ở Bước 2, chuyển sang viết kịch bản hoàn chỉnh.

**Nhắn trong Antigravity:**
> *"Dùng `yt-script` viết kịch bản video dài khoảng [8 phút] cho tiêu đề đã chốt: '[tiêu đề bạn chọn]'. Ý chính mình muốn truyền đạt gồm: [liệt kê 3–4 gạch đầu dòng ý của bạn hoặc số liệu thật bạn có]."*

**Quy trình AI sẽ chạy cho bạn:**
1. Viết **5 phương án hook** (15 giây đầu) theo 21 công thức trong [`hooks.json`](skills/yt-script/hooks.json).
2. Tự động chạy [`hookscore.py`](skills/yt-script/hookscore.py) để chấm điểm và lọc ra **2 hook tốt nhất** kèm giải thích điểm yếu/điểm mạnh.
3. Viết trọn vẹn kịch bản theo từng nhịp: **Hook -> Câu chuyển (0:15–0:45, không intro dài dòng) -> Thân bài (mỗi nhịp đều có `[ON SCREEN: ...]` để nhắc hình ảnh minh họa) -> Payoff -> 1 CTA chốt video**.
4. Bạn đọc nhẩm thành tiếng kịch bản đó, chỉnh lại những từ chưa thuận miệng rồi bấm máy quay/thu âm.

---

### Bước 4: Quay thô & tạo danh sách cắt dựng tự động (`/yt-edit`)

Sau khi quay xong file video thô (chưa cần cắt ghép kỹ), bạn xuất ra file phụ đề `.srt` (hoặc `.vtt` / Whisper `.json`):
* **Cách nhanh 1:** Kéo video vào CapCut -> tạo phụ đề tự động tiếng Việt -> Export `.srt`.
* **Cách nhanh 2:** Dùng Whisper (`--language vi`) hoặc upload video ở chế độ **Không công khai (Unlisted)** lên YouTube để tải file phụ đề tự động `.srt`.

**Nhắn trong Antigravity:**
> *"Dùng `yt-edit` chạy `deadair.py` cho file phụ đề `[đường dẫn file .srt]` với ngưỡng `--floor 0.45` để lọc khoảng lặng, từ đệm và câu nói vấp giúp mình."*

**Kết quả nhận được:** Danh sách timecode chính xác từng đoạn `DEAD` (im lặng), `FILLER` (`à`, `ờ`, `ừm`, `thì`...), `REPEAT` (câu quay lại 2 lần) và tổng thời lượng rút gọn được. Bạn chỉ việc mở trình dựng video cắt theo các mốc này.

---

### Bước 5: Tạo Chapters, Mô tả SEO & trích Shorts trước khi đăng (`/yt-chapters`, `/yt-seo`, `/yt-shorts`)

Sau khi đã có bản dựng hoàn chỉnh (và file `.srt` của bản final):

1. **Tạo Chapters chuẩn YouTube:**
   > *"Dùng `yt-chapters` chạy `chapters.py` trên `[file_final.srt]` rồi đặt lại tên từng mốc thời gian cho hấp dẫn theo giọng văn của mình."*
   *(Đảm bảo bắt đầu từ `00:00`, ít nhất 3 mốc, mỗi mốc ≥ 10 giây để YouTube chắc chắn hiển thị thanh chapter.)*
2. **Viết Mô tả & SEO:**
   > *"Dùng `yt-seo` viết mô tả chuẩn tìm kiếm tiếng Việt, kèm 3 truy vấn tìm kiếm mục tiêu và bộ tag gọn cho video này (gộp luôn danh sách chapters vừa tạo)."*
3. **Cắt video Shorts từ video dài để kéo traffic:**
   > *"Dùng `yt-shorts` đọc `[file_final.srt]` tìm 5 đoạn 20–55 giây đứng độc lập hay nhất, viết lại câu hook mới cho từng Short và chấm điểm qua `hookscore.py`."*

---

### Bước 6: Đăng video & tối ưu cho video tiếp theo (`/yt-comment`, `/yt-retention`, `/yt-audit`)

* **Trong 2–3 giờ đầu sau khi đăng (`/yt-comment`):** Copy các bình luận mới dán vào chat:
  > *"Dùng `yt-comment` phân loại đống bình luận này, chọn 1 câu nên ghim và viết giúp mình câu trả lời ngắn dưới 35 từ đúng giọng `voice.md`."*
* **Sau 2–7 ngày (`/yt-retention`):** Vào **YouTube Studio -> Video -> Số liệu phân tích (Analytics) -> Mức độ tương tác -> Giữ chân người xem -> Tải xuống CSV**, rồi nhắn:
  > *"Dùng `yt-retention` phân tích `[retention.csv]` kèm `[file_final.srt]` xem video này tụt ở đâu và cần sửa đúng 1 điểm gì cho video sau."*
* **Sau khi đã có 5–10+ video (`/yt-audit`):**
  > *"Dùng `yt-audit` đánh giá kênh `[URL kênh hoặc danh sách 10 video gần nhất]` để tìm ra 1 điểm nghẽn lớn nhất mình cần sửa tuần này."*

---

## 3. Tra cứu nhanh 11 Skill & 6 Tool Python

| Lệnh / Skill | Dùng khi nào | Tool Python chạy kèm (Local, 0 token) |
| :--- | :--- | :--- |
| `/yt-viral` | Tìm video vượt chuẩn trong ngách | [`swipe.py`](skills/yt-viral/swipe.py) |
| `/yt-plan` | Lập lịch đăng theo số giờ rảnh thực tế | — |
| `/yt-package` | Đặt cặp Tiêu đề + chữ Thumbnail chống trùng | [`title.py`](skills/yt-package/title.py) |
| `/yt-script` | Viết kịch bản từ ý tưởng + chấm 5 hook | [`hookscore.py`](skills/yt-script/hookscore.py) |
| `/yt-edit` | Xuất danh sách timecode cắt khoảng lặng/nói vấp | [`deadair.py`](skills/yt-edit/deadair.py) |
| `/yt-chapters` | Chia mốc thời gian hợp lệ YouTube | [`chapters.py`](skills/yt-chapters/chapters.py) |
| `/yt-seo` | Viết 2 dòng đầu mô tả, từ khóa tìm kiếm, tags | — |
| `/yt-shorts` | Tìm và viết lại hook cho Shorts từ video dài | [`hookscore.py`](skills/yt-script/hookscore.py) |
| `/yt-comment` | Phân loại bình luận, chọn câu ghim, viết reply | — |
| `/yt-retention` | Đọc CSV giữ chân người xem tìm lỗi Hook/Cliff/Slide | [`retention.py`](skills/yt-retention/retention.py) |
| `/yt-audit` | Tổng kiểm kênh và chốt 1 việc cần sửa nhất | `title.py`, `hookscore.py` |

### Chạy thủ công 6 tool Python bằng terminal (nếu muốn)

```powershell
python skills/yt-script/hookscore.py --hook "Nếu bạn mới làm YouTube, đây là lỗi khiến video mất 60% người xem."
python skills/yt-package/title.py --title "Mình thử đăng 4 video trong 30 ngày" --thumb "KẾT QUẢ BẤT NGỜ"
python skills/yt-edit/deadair.py transcript.srt --floor 0.45
python skills/yt-chapters/chapters.py transcript.srt --target 7
python skills/yt-retention/retention.py retention.csv --duration 600 --transcript transcript.srt
python skills/yt-viral/swipe.py collected.json --min 2.0
```

---

## 4. Dùng với công cụ AI khác (tùy chọn)

* **Gemini Web (Google AI Pro) / ChatGPT Web:** Copy nội dung file `SKILL.md` cần dùng cùng nội dung [`voice.md`](voice.md) dán vào đầu cuộc trò chuyện (hoặc tạo thành **Gem** trên Gemini). Phần phân tích từ file CSV/SRT bạn tự chạy lệnh Python ở trên rồi dán kết quả vào chat.
* **Claude Code:** Copy `skills/yt-*` vào `~/.claude/skills/` (hoặc `.claude/skills/` trong project) và copy `voice.md` vào `~/.claude/youtube/voice.md`.

---

## 5. Lưu ý quan trọng (The fine print)

* **`hookscore.py` là thước đo tham khảo (heuristic), không phải máy đoán view:** Điểm thấp là tín hiệu nên viết lại hook cho rõ số liệu/nỗi đau/tò mò hơn; điểm cao không tự động đảm bảo video sẽ triệu view.
* **Nhãn công thức của `/yt-viral` chỉ đánh giá phần chữ ở tiêu đề**, không khẳng định đó là nguyên nhân duy nhất khiến video thắng.
* **`/yt-viral` chỉ đọc dữ liệu công khai**, tuyệt đối không đăng nhập hay dùng cookie/mật khẩu tài khoản YouTube của bạn.
* **Không bịa số liệu:** Mọi skill đều bị ràng buộc không tự bịa số liệu, phần trăm hay kết quả thử nghiệm nếu bạn không cung cấp.

---

## Giấy phép

MIT — Tự do sử dụng, chỉnh sửa và tùy biến cho kênh của bạn.
