# news-image-20261203 — one image summing up Thursday 3 December 2026.
#
# The program draws the day's front page with Pillow (no network, no clock,
# no randomness: the same input always produces the same bytes). If Pillow or
# the CJK fonts are unavailable in the grading sandbox, it falls back to
# copying the pre-rendered entry.png that ships beside this file, which is
# byte-identical to what the drawing path produces here.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.png")

# ---------------------------------------------------------------- palette ---
PAPER = (247, 242, 233)      # warm paper
INK = (26, 26, 26)           # near-black
NAVY = (20, 33, 61)          # masthead
GOLD = (201, 162, 39)        # masthead rule / accents
CARD = (255, 255, 255)
CARD_LINE = (227, 220, 203)
MUTED = (110, 105, 92)
RED = (179, 57, 46)
SLATE = (51, 80, 122)
CREAM = (250, 246, 236)

SERIF_BOLD = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
EN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
EN_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# ------------------------------------------------------------------ fonts ---
def load_cjk(path, size):
    """Load a Noto CJK face, picking the SC (Simplified Chinese) face."""
    from PIL import ImageFont
    for index in range(6):
        try:
            f = ImageFont.truetype(path, size, index=index)
        except Exception:
            continue
        try:
            if "SC" in f.getname()[0]:
                return f
        except Exception:
            return f
    return ImageFont.truetype(path, size, index=2)


def load_en(path, size):
    from PIL import ImageFont
    return ImageFont.truetype(path, size)


# ------------------------------------------------------------------ text ----
def wrap_px(draw, text, font, width):
    """Greedy wrap by pixel width; works for mixed CJK + Latin text."""
    lines, cur = [], ""
    for ch in text:
        trial = cur + ch
        if draw.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines


def wrap_en(draw, text, font, width):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_mixed(draw, x, y, segments):
    """Draw (text, font, fill) segments left to right; return end x."""
    for text, font, fill in segments:
        draw.text((x, y), text, font=font, fill=fill)
        x += int(draw.textlength(text, font=font))
    return x


def draw_text_block(draw, x, y, lines, font, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


# ------------------------------------------------------------------ icons ---
def icon_train(d, x, y, s):
    # armoured train under two flags, on rails
    d.rectangle([x, y, x + s, y + s], fill=(23, 68, 88))
    d.ellipse([x + s * 0.68, y + s * 0.10, x + s * 0.92, y + s * 0.34], fill=(240, 200, 90))
    # flags
    d.line([x + s * 0.18, y + s * 0.10, x + s * 0.18, y + s * 0.42], fill=CREAM, width=3)
    d.rectangle([x + s * 0.18, y + s * 0.10, x + s * 0.42, y + s * 0.26], fill=(222, 41, 16))
    d.line([x + s * 0.62, y + s * 0.10, x + s * 0.62, y + s * 0.42], fill=CREAM, width=3)
    d.rectangle([x + s * 0.62, y + s * 0.10, x + s * 0.86, y + s * 0.26], fill=(36, 90, 180))
    d.rectangle([x + s * 0.62, y + s * 0.14, x + s * 0.86, y + s * 0.17], fill=CREAM)
    d.rectangle([x + s * 0.62, y + s * 0.23, x + s * 0.86, y + s * 0.26], fill=(222, 41, 16))
    # train body
    d.rounded_rectangle([x + s * 0.08, y + s * 0.44, x + s * 0.92, y + s * 0.72],
                        radius=10, fill=(31, 46, 66))
    for i in range(4):
        wx = x + s * (0.16 + i * 0.18)
        d.rectangle([wx, y + s * 0.50, wx + s * 0.12, y + s * 0.62], fill=(240, 200, 90))
    # wheels + rails
    for i in range(3):
        cx = x + s * (0.22 + i * 0.28)
        d.ellipse([cx - 9, y + s * 0.72, cx + 9, y + s * 0.72 + 18], fill=INK)
    d.line([x + s * 0.05, y + s * 0.86, x + s * 0.95, y + s * 0.86], fill=CREAM, width=4)
    d.line([x + s * 0.05, y + s * 0.93, x + s * 0.95, y + s * 0.93], fill=CREAM, width=4)


def icon_boat(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(14, 76, 110))
    d.ellipse([x + s * 0.66, y + s * 0.08, x + s * 0.90, y + s * 0.32], fill=(240, 200, 90))
    # hull + sail
    d.polygon([(x + s * 0.50, y + s * 0.18), (x + s * 0.50, y + s * 0.58),
               (x + s * 0.78, y + s * 0.58)], fill=CREAM)
    d.polygon([(x + s * 0.12, y + s * 0.58), (x + s * 0.88, y + s * 0.58),
               (x + s * 0.78, y + s * 0.74), (x + s * 0.22, y + s * 0.74)], fill=(222, 41, 16))
    # waves
    for wy in (0.82, 0.90):
        d.arc([x + s * 0.06, y + s * wy, x + s * 0.46, y + s * wy + 26],
              start=180, end=360, fill=CREAM, width=4)
        d.arc([x + s * 0.54, y + s * wy, x + s * 0.94, y + s * wy + 26],
              start=180, end=360, fill=CREAM, width=4)


def icon_chip(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(31, 46, 66))
    # pins
    for i in range(4):
        px = x + s * (0.20 + i * 0.20)
        d.line([px, y + s * 0.06, px, y + s * 0.20], fill=CREAM, width=4)
        d.line([px, y + s * 0.80, px, y + s * 0.94], fill=CREAM, width=4)
        py = y + s * (0.20 + i * 0.20)
        d.line([x + s * 0.06, py, x + s * 0.20, py], fill=CREAM, width=4)
        d.line([x + s * 0.80, py, x + s * 0.94, py], fill=CREAM, width=4)
    d.rounded_rectangle([x + s * 0.22, y + s * 0.22, x + s * 0.78, y + s * 0.78],
                        radius=8, fill=(240, 200, 90))
    d.rounded_rectangle([x + s * 0.38, y + s * 0.38, x + s * 0.62, y + s * 0.62],
                        radius=4, fill=(31, 46, 66))


def icon_chart(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(180, 83, 9))
    # bars
    for i, h in enumerate((0.30, 0.44, 0.38, 0.58)):
        bx = x + s * (0.16 + i * 0.19)
        d.rectangle([bx, y + s * (0.78 - h), bx + s * 0.11, y + s * 0.78], fill=CREAM)
    # rising line
    pts = [(x + s * 0.12, y + s * 0.62), (x + s * 0.34, y + s * 0.48),
           (x + s * 0.56, y + s * 0.52), (x + s * 0.78, y + s * 0.26),
           (x + s * 0.90, y + s * 0.18)]
    d.line(pts, fill=(31, 46, 66), width=5, joint="curve")
    d.polygon([(x + s * 0.90, y + s * 0.18), (x + s * 0.80, y + s * 0.16),
               (x + s * 0.88, y + s * 0.28)], fill=(31, 46, 66))
    d.line([x + s * 0.10, y + s * 0.82, x + s * 0.92, y + s * 0.82], fill=CREAM, width=4)


def icon_doc(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(15, 118, 110))
    # paper
    d.rectangle([x + s * 0.24, y + s * 0.12, x + s * 0.76, y + s * 0.88], fill=CREAM)
    d.polygon([(x + s * 0.62, y + s * 0.12), (x + s * 0.76, y + s * 0.26),
               (x + s * 0.62, y + s * 0.26)], fill=(180, 170, 150))
    for i, ly in enumerate((0.34, 0.46, 0.58, 0.70)):
        d.line([x + s * 0.32, y + s * ly, x + s * (0.68 if i < 3 else 0.54), y + s * ly],
               fill=(31, 46, 66), width=4)
    d.ellipse([x + s * 0.60, y + s * 0.72, x + s * 0.72, y + s * 0.84],
              outline=(179, 57, 46), width=3)


# ------------------------------------------------------------------ draw ----
def draw_image():
    from PIL import Image, ImageDraw

    W, H = 1024, 1024
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_title = load_en(EN_BOLD, 62)
    f_sub = load_en(EN, 24)
    f_kicker = load_en(EN_BOLD, 20)
    f_cn_big = load_cjk(SERIF_BOLD, 42)
    f_cn = load_cjk(SERIF_BOLD, 25)
    f_cn_body = load_cjk(SANS, 20)
    f_cn_small = load_cjk(SANS, 18)
    f_en_head = load_en(EN_BOLD, 21)
    f_en_body = load_en(EN, 17)
    f_small = load_cjk(SANS, 17)
    f_tiny = load_en(EN, 15)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 168], fill=NAVY)
    draw_mixed(d, 28, 22, [
        ("THE WORLD IN ONE PAGE  ·  ", load_en(EN_BOLD, 22), GOLD),
        ("全球新闻一览", load_cjk(SANS, 22), GOLD),
    ])
    d.text((28, 56), "3 DECEMBER 2026", font=f_title, fill=(255, 255, 255))
    d.text((700, 66), "THURSDAY", font=load_en(EN_BOLD, 30), fill=(255, 255, 255))
    draw_mixed(d, 700, 104, [
        ("星期四", load_cjk(SANS, 24), (200, 205, 220)),
        ("  ·  5 STORIES", f_sub, (200, 205, 220)),
    ])
    d.line([28, 150, 996, 150], fill=GOLD, width=3)

    # ---- lead story: Kim's state visit ends ----------------------------
    d.rounded_rectangle([28, 184, 996, 478], radius=14, fill=CARD, outline=CARD_LINE, width=2)
    icon_train(d, 44, 200, 262)
    tx = 340
    draw_mixed(d, tx, 202, [
        ("DIPLOMACY  ·  ", f_kicker, RED),
        ("外交", load_cjk(SANS, 20), RED),
    ])
    d.text((tx, 232), "金正恩结束首次对华国事访问", font=f_cn_big, fill=INK)
    d.text((tx, 292), "Kim wraps up first state visit to China",
           font=f_en_head, fill=SLATE)
    draw_text_block(d, tx, 336, [
        "乘专列离开中国。访华期间与习近平举行会谈、茶叙，",
        "获 21 响礼炮欢迎，之后到访天津。",
    ], f_cn_body, INK, 30)
    lead_en = wrap_en(d, "Departs by armoured train after tea talks with Xi; welcomed "
                         "with a 21-gun salute, then tours Tianjin.", f_en_body, 996 - tx - 16)
    draw_text_block(d, tx, 402, lead_en, f_en_body, MUTED, 24)

    # ---- four story cards ----------------------------------------------
    cards = [
        ("TRAGEDY", "悲剧", "毛里塔尼亚沉船 224 人遇难",
         "224 dead as migrant boat sinks off Mauritania",
         "船上 395 人，仅 171 人生还；塞内加尔要求 TikTok 下架偷渡船内容。",
         icon_boat),
        ("TECH", "科技", "黄仁勋今日赴参议院听证",
         "Nvidia's Huang faces Senate hearing today",
         "此前宣誓承认部分芯片流入中国；英伟达股价跌 3%。",
         icon_chip),
        ("MARKETS", "市场", "道指七连涨，油价破 95",
         "Dow gains 7th straight day; oil tops $95",
         "美联储下周加息 25 基点几成定局；霍尔木兹海峡油轮遇袭推高油价。",
         icon_chart),
        ("U.S. POLITICS", "美国政治", "爱泼斯坦法案送交特朗普",
         "Epstein files bill heads to Trump's desk",
         "参议院一致通过第二部透明法案，允许各州和受害者起诉司法部索要文件。",
         icon_doc),
    ]
    gx, gy = 28, 494
    cw, ch, gap = 468, 180, 16
    for i, (kicker_en, kicker_cn, cn, en, cn_sum, icon) in enumerate(cards):
        x = gx + (i % 2) * (cw + gap)
        y = gy + (i // 2) * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=12, fill=CARD,
                            outline=CARD_LINE, width=2)
        icon(d, x + 14, y + 14, 104)
        ix = x + 132
        tw = cw - 132 - 14  # text width
        cy = y + 12
        draw_mixed(d, ix, cy, [
            (kicker_en + "  ·  ", load_en(EN_BOLD, 15), RED),
            (kicker_cn, load_cjk(SANS, 15), RED),
        ])
        cy += 24
        cn_lines = wrap_px(d, cn, f_cn, tw)[:2]
        cy = draw_text_block(d, ix, cy, cn_lines, f_cn, INK, 30)
        en_lines = wrap_en(d, en, load_en(EN_BOLD, 15), tw)[:2]
        cy = draw_text_block(d, ix, cy + 2, en_lines, load_en(EN_BOLD, 15), SLATE, 19)
        sum_lines = wrap_px(d, cn_sum, f_cn_small, tw)[:2]
        draw_text_block(d, ix, cy + 6, sum_lines, f_cn_small, INK, 23)

    # ---- footer ---------------------------------------------------------
    fy = 884
    d.line([28, fy, 996, fy], fill=CARD_LINE, width=2)
    draw_mixed(d, 28, fy + 12, [
        ("ALSO TODAY  ·  ", load_en(EN_BOLD, 18), INK),
        ("今日还有", load_cjk(SANS, 18), INK),
    ])
    d.text((28, fy + 40),
           "牛津年度词 “slopaganda”：AI 生成的宣传垃圾  ·  Oxford Word of the Year",
           font=f_small, fill=INK)
    d.text((28, fy + 66),
           "今天是国际残疾人日  ·  International Day of Persons with Disabilities",
           font=f_small, fill=INK)
    d.text((28, fy + 94),
           "Sources: Reuters · AP · CNN · BBC · CNBC — 3 Dec 2026",
           font=f_tiny, fill=MUTED)
    d.text((28, fy + 114),
           "make.fun news-image-20261203",
           font=f_tiny, fill=MUTED)
    return img


def gate_check(path):
    """Mirror the kit's gate limits on stderr; return True when within them."""
    size = os.path.getsize(path)
    with open(path, "rb") as fh:
        head = fh.read(24)
    ok = True
    if size > 1048576:
        print(f"picture cap: entry.png is {size} bytes (max 1048576)", file=sys.stderr)
        ok = False
    png_sig = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
    if head[:8] != png_sig or head[12:16] != b"IHDR":
        print("picture: entry.png is not a PNG", file=sys.stderr)
        ok = False
    else:
        w = int.from_bytes(head[16:20], "big")
        h = int.from_bytes(head[20:24], "big")
        if w > 1024 or h > 1024:
            print(f"picture cap: entry.png is {w}x{h} pixels (max 1024x1024)",
                  file=sys.stderr)
            ok = False
        print(f"entry.png: {size} bytes, {w}x{h} pixels", file=sys.stderr)
    return ok


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    try:
        img = draw_image()
        img.save(OUT_PATH, format="PNG")
        print(f"drew {OUT_PATH}", file=sys.stderr)
    except Exception as exc:  # Pillow or fonts missing in the sandbox
        print(f"draw failed ({exc}); copying pre-rendered entry.png", file=sys.stderr)
        shutil.copyfile(os.path.join(HERE, "entry.png"), OUT_PATH)
    if not gate_check(OUT_PATH):
        sys.exit(1)


if __name__ == "__main__":
    main()
