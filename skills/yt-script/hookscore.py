#!/usr/bin/env python3
"""hookscore.py - score a YouTube hook before you waste a take on it.

Five properties, 0-100 each, and a verdict that is 60% the mean and 40% the weakest one. The
weakest-link weighting is deliberate: a hook with four strong properties and one dead one is a hook
that leaks at the dead one, and averaging hides that.

    python3 hookscore.py hooks.txt            # one hook per line, ranked
    python3 hookscore.py --hook "one line"    # score a single hook
    python3 hookscore.py --json hooks.txt     # machine-readable

WHAT THIS CAN AND CANNOT TELL YOU. Measured against 74 real short-form hooks (first 15 seconds of
auto-captions, top-8 and bottom-8 by views across five channels): it separates deliberately bad
hooks from real ones well, and it separates a creator's own hits from their own misses barely at
all. Treat a low score as a reason to look again, never a high score as a promise.
"""
import json, os, re, sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "hooks.json"), encoding="utf-8") as fh:
    FORMULAS = json.load(fh)["hooks"]

FILLER = {"basically","actually","literally","just","really","very","so","kind","sort","like",
          "guys","hey","welcome","today","video","subscribe","channel",
          "kiểu","nhé","nha","ạ","chào","hôm","nay","đăng","ký","kênh","xin"}
FILLER_PHRASES = re.compile(r"\b(thực ra|cơ bản là|xin chào|hôm nay|đăng ký kênh|mọi người ơi)\b", re.I)
VAGUE = {"amazing","incredible","insane","crazy","huge","massive","game","changer","secret",
         "powerful","ultimate","best","revolutionary","mind","blowing","unbelievable",
         "tuyệt","đỉnh","khủng","siêu","bá","thần","hoàn","hảo","đột","phá"}
VAGUE_PHRASES = re.compile(r"\b(tuyệt vời|đỉnh cao|khủng khiếp|bí mật|thần thánh|hoàn hảo|đột phá|hay nhất|bất ngờ)\b", re.I)
CONCRETE = re.compile(r"\b(\d[\d,.]*\s?(%|k|m|x|s|h|triệu|tỷ|nghìn|ngàn)?|\$\d|\d+\s?(second|minute|hour|day|week|month|year|giây|phút|giờ|ngày|tuần|tháng|năm|đồng|vnđ)s?)\b", re.I)
YOU = re.compile(r"\b(you|your|you're|youre|yourself|bạn|các bạn|mọi người|người xem|anh em)\b", re.I)
STAKE = re.compile(r"\b(lose|lost|wasting|waste|quit|fail|broke|cost|risk|before|stop|never|die|dying|dead|mất|phí|lãng phí|bỏ cuộc|thất bại|lỗi|hỏng|tụt|chết|rủi ro|trước khi|đừng|ngừng|không bao giờ|sai lầm)\b", re.I)
CURIOSITY = re.compile(r"\b(why|how|what|which|until|before|but|nobody|almost|except|reason|actually|tại sao|vì sao|làm sao|làm thế nào|cách nào|điều gì|cái gì|nhưng|trừ khi|lý do|bí quyết|thực chất|ít ai|hiếm ai)\b", re.I)

def words(t): return re.findall(r"[\w'%$.]+", t.lower())

def specificity(t):
    w = words(t)
    if not w: return 0
    nums = len(CONCRETE.findall(t))
    vague = sum(1 for x in w if x in VAGUE) + len(VAGUE_PHRASES.findall(t))
    filler = sum(1 for x in w if x in FILLER) + len(FILLER_PHRASES.findall(t))
    s = 34 + nums * 22 - vague * 14 - filler * 5
    # proper nouns that are not sentence-initial read as named things
    s += min(18, 6 * sum(1 for x in t.split()[1:] if x[:1].isupper()))
    return max(0, min(100, s))

def address(t):
    n = len(YOU.findall(t))
    first = 30 if YOU.search(" ".join(t.split()[:8])) else 0
    return max(0, min(100, 26 + n * 20 + first))

def stakes(t):
    n = len(STAKE.findall(t))
    return max(0, min(100, 22 + n * 26 + (14 if CONCRETE.search(t) else 0)))

def curiosity(t):
    n = len(CURIOSITY.findall(t))
    q = 18 if t.strip().endswith("?") else 0
    # a hook that resolves itself has no gap left
    closed = -18 if re.search(r"\b(because|so that|which means|bởi vì|vì thế|nên là|tức là)\b", t, re.I) else 0
    return max(0, min(100, 24 + n * 17 + q + closed))

def brevity(t):
    n = len(words(t))
    if n == 0: return 0
    # Vietnamese syllables run ~12-34 tokens in 10 seconds at ~160 wpm; English is 9-24 words
    has_vi = any(ord(c) > 127 for c in t)
    lo, hi = (12, 34) if has_vi else (9, 24)
    if lo <= n <= hi: return 100
    if n < lo:  return max(30, 100 - (lo - n) * 10)
    return max(10, 100 - (n - hi) * 6)

PROPS = [("SPECIFICITY", specificity), ("ADDRESS", address), ("STAKES", stakes),
         ("CURIOSITY", curiosity), ("BREVITY", brevity)]

def classify(t):
    best, hits = None, 0
    for f in FORMULAS:
        n = sum(1 for p in f["match"] if re.search(p, t, re.I))
        if n > hits: best, hits = f, n
    return (best["name"] if best else "Unclassified"), hits

def score(t):
    parts = {n: fn(t) for n, fn in PROPS}
    vals = list(parts.values())
    verdict = round(0.6 * (sum(vals) / len(vals)) + 0.4 * min(vals))
    name, hits = classify(t)
    return parts, verdict, name, hits

def band(v): return "STRONG" if v >= 72 else "WORKABLE" if v >= 55 else "WEAK"

def report(t, parts, verdict, name, hits):
    print(f"\n  {t.strip()}")
    print(f"  {'-' * min(72, max(20, len(t.strip())))}")
    for k, v in parts.items():
        print(f"    {k:<12} {v:3d}  {'#' * (v // 5)}")
    print(f"    {'VERDICT':<12} {verdict:3d}  {band(verdict)}")
    print(f"    formula      {name}" + (f"  ({hits} pattern{'s' if hits != 1 else ''} matched)" if hits else "  (no formula matched - that is usually a summary, not a hook)"))
    low = min(parts, key=parts.get)
    print(f"    weakest      {low} - {FIX[low]}")

FIX = {
 "SPECIFICITY": "thay tính từ chung chung bằng con số, tên cụ thể hoặc mốc thời gian",
 "ADDRESS": "nhắc trực tiếp 'bạn' / 'mọi người' ngay trong 6-8 từ đầu",
 "STAKES": "nêu rõ cái giá phải trả nếu người xem tiếp tục làm cách cũ",
 "CURIOSITY": "cắt bỏ nửa câu tự giải đáp để giữ khoảng trống tò mò",
 "BREVITY": "gọn trong 12-34 âm tiết (~10 giây nói). Đọc thành tiếng và ngắt ở chỗ hết hơi",
}

def main():
    a = sys.argv[1:]
    as_json = "--json" in a
    a = [x for x in a if x != "--json"]
    if "--hook" in a:
        lines = [a[a.index("--hook") + 1]]
    elif a and os.path.exists(a[0]):
        lines = [l for l in open(a[0], encoding="utf-8", errors="replace").read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1 if not a else 0)
    out = []
    for t in lines:
        parts, verdict, name, hits = score(t)
        out.append({"hook": t.strip(), "properties": parts, "verdict": verdict,
                    "band": band(verdict), "formula": name, "matched": hits})
    out.sort(key=lambda r: -r["verdict"])
    if as_json:
        print(json.dumps([{k: v for k, v in r.items() if k != "matched"} for r in out], indent=1, ensure_ascii=False)); return
    for r in out:
        report(r["hook"], r["properties"], r["verdict"], r["formula"], r["matched"])
    if len(out) > 1:
        print(f"\n  winner: {out[0]['hook'].strip()}  ({out[0]['verdict']}, {out[0]['band']})\n")

if __name__ == "__main__":
    main()
