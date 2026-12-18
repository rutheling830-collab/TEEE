# -*- coding: utf-8 -*-
"""Apply the Gold Color System to the admin page (creates index-gold.html next to the source)."""
import base64, io, os, re
from PIL import Image

SRC = r'E:\workspace\login-page-optimization\index.html'
DST = r'E:\workspace\login-page-optimization\index-gold.html'

s = open(SRC, encoding='utf-8').read()

# 1. icon sprite: indigo #3949AB accents (tree / refresh) -> gold-800 #7B4700 (matches text-brand)
m = re.search(r"data:image/png;base64,([A-Za-z0-9+/=]+)", s)
b64 = m.group(1)
im = Image.open(io.BytesIO(base64.b64decode(b64))).convert('RGBA')
px = im.load()
for y in range(im.size[1]):
    for x in range(im.size[0]):
        r, g, b, a = px[x, y]
        if (r, g, b) == (57, 73, 171):
            px[x, y] = (123, 71, 0, a)
buf = io.BytesIO(); im.save(buf, format='PNG', optimize=True)
s = s.replace(b64, base64.b64encode(buf.getvalue()).decode(), 1)

# 2. dark sprite (white -> navy-900 #1B2632) for icons placed on gold surfaces
im2 = Image.open(io.BytesIO(buf.getvalue())).convert('RGBA')
px2 = im2.load()
for y in range(im2.size[1]):
    for x in range(im2.size[0]):
        r, g, b, a = px2[x, y]
        if (r, g, b) == (255, 255, 255):
            px2[x, y] = (27, 38, 50, a)
buf2 = io.BytesIO(); im2.save(buf2, format='PNG', optimize=True)
navy_b64 = base64.b64encode(buf2.getvalue()).decode()

# 3. :root block
root_new = """    :root {
      color-scheme: light;
      /* ============================================================
         Gold Color System v1.0（来源：color-system-gold/金色色彩方案.html）
         Primitive → Semantic → 本页别名，业务样式只读最下面一组别名
         功能状态色与紫色方案完全一致：success #00871C / warning #FAAD14 / error #B62438 / info #1A73D6
         ============================================================ */
      /* Primitive · 金色主色（Burning Flame #FFB162 = 400） */
      --brand-50: #fff5ec;  --brand-100: #ffebda; --brand-200: #ffdcbb; --brand-300: #ffca99;
      --brand-400: #ffb162; --brand-500: #f69300; --brand-600: #cf7b00; --brand-700: #a66200;
      --brand-800: #7b4700; --brand-900: #532e00;
      /* Primitive · 暖砂中性（Palladian #EEE9DF = 200，Oatmeal #C9C1B1 = 400） */
      --sand-50: #faf6ef;  --sand-100: #f4f0e7; --sand-200: #eee9df; --sand-300: #dfd8cc;
      --sand-400: #c9c1b1; --sand-500: #aea38f; --sand-600: #91856b; --sand-700: #766749;
      --sand-800: #5b4b28; --sand-900: #40300d; --sand-950: #2a1d00;
      /* Primitive · 深海军蓝（Blue Fantastic #2C3B4D = 800，Abyssal #1B2632 = 900） */
      --navy-50: #f5f7f9;  --navy-100: #eceff2; --navy-200: #dadee3; --navy-300: #bec5cd;
      --navy-400: #9ba6b2; --navy-500: #738293; --navy-600: #4e5f73; --navy-700: #36465a;
      --navy-800: #2c3b4d; --navy-900: #1b2632; --navy-950: #0d141d;
      /* Primitive · 状态色（与紫色方案一致） */
      --success-50: #edfbed; --success-200: #c1ebc0; --success-600: #00871c; --success-700: #006d15;
      --error-50: #fff4f3;   --error-600: #b62438;   --error-700: #a60f2c;

      /* Semantic tokens */
      --color-bg-page: var(--sand-100);
      --color-bg-surface: #ffffff;
      --color-text-primary: var(--navy-900);
      --color-text-secondary: var(--navy-700);
      --color-text-tertiary: var(--navy-600);
      --color-border-subtle: var(--sand-300);
      --color-border-strong: var(--sand-600);
      --color-brand-default: var(--brand-400);
      --color-brand-hover: var(--brand-500);
      --color-brand-subtle: var(--brand-50);
      --color-text-brand: var(--brand-800);
      --color-border-brand: var(--brand-600);
      --color-border-focus: var(--brand-600);
      --color-on-brand: var(--navy-900);

      /* 页面别名 → 语义 Token（--navy-800 / --navy-900 直接复用 Primitive） */
      --brand: var(--color-brand-default);
      --brand-hover: var(--color-brand-hover);
      --brand-soft: var(--color-brand-subtle);
      --accent: var(--color-text-brand);
      /* 中性面与线 */
      --bg: var(--color-bg-page);
      --surface: var(--color-bg-surface);
      --surface-subtle: var(--sand-200);
      --line: var(--color-border-subtle);
      --line-strong: var(--color-border-strong);
      /* 文字墨色 */
      --ink-1: var(--color-text-primary);
      --ink-2: var(--color-text-secondary);
      --ink-3: var(--color-text-tertiary);
      --ink-4: var(--color-text-tertiary);
      /* 语义色 */
      --success-bg: var(--success-50);
      --success-ink: var(--success-700);
      --neutral-bg: var(--sand-200);
      --neutral-ink: var(--navy-700);
      --danger: var(--error-600);
      --danger-hover: var(--error-700);
      --danger-soft: var(--error-50);
      /* 阴影（海军蓝 / 金色调） */
      --shadow-1: 0 1px 2px rgba(13, 20, 29, .05), 0 2px 6px rgba(13, 20, 29, .05);
      --shadow-2: 0 1px 2px rgba(120, 70, 0, .20), 0 2px 6px rgba(214, 140, 20, .30);
      --shadow-3: 0 12px 32px rgba(13, 20, 29, .20), 0 2px 8px rgba(13, 20, 29, .08);
      --drawer-width: 250px;
      font: 14px/1.5 Roboto, Arial, sans-serif;
      color: var(--ink-1);
    }
"""
pat = re.compile(r"    :root \{\n      color-scheme: light;.*?      color: var\(--ink-1\);\n    \}\n", re.S)
assert len(pat.findall(s)) == 1
s = pat.sub(lambda _: root_new, s, count=1)

reps = [
("::selection { background: #d8def7; color: var(--ink-1); }",
 "::selection { background: var(--brand-200); color: var(--navy-900); }"),
(":focus-visible { outline: 2px solid #6e7dd0; outline-offset: 2px; }",
 ":focus-visible { outline: 2px solid var(--color-border-focus); outline-offset: 2px; }"),
("box-shadow: 0 1px 2px rgba(10, 14, 45, .20), 0 2px 8px rgba(10, 14, 45, .12); }",
 "box-shadow: 0 1px 2px rgba(13, 20, 29, .22), 0 2px 8px rgba(13, 20, 29, .14); }"),
(".environment { display: inline-flex; align-items: center; margin-right: 4px; color: #d5dbf5; }",
 ".environment { display: inline-flex; align-items: center; margin-right: 4px; color: var(--sand-400); }"),
("color: #c7cde8; white-space: nowrap; font-weight: 500; }",
 "color: var(--sand-300); white-space: nowrap; font-weight: 500; }"),
(".nav-item.group { background: transparent; color: #9aa3cd; }",
 ".nav-item.group { background: transparent; color: var(--sand-500); }"),
(".nav-item.current { margin-left: 6px; padding-left: 16px; border-left: 3px solid #93a4ff; border-top-right-radius: 48px; background: var(--brand); color: #fff; }",
 ".nav-item.current { margin-left: 6px; padding-left: 16px; border-left: 3px solid var(--brand-200); border-top-right-radius: 48px; background: var(--brand); color: var(--color-on-brand); }"),
(".tab { display: inline-flex; align-items: center; gap: 8px; padding: 0 16px; border-bottom: 2px solid var(--brand); color: var(--brand); font-weight: 500; }",
 ".tab { display: inline-flex; align-items: center; gap: 8px; padding: 0 16px; border-bottom: 2px solid var(--brand-500); color: var(--accent); font-weight: 500; }"),
(".button.primary { background: var(--brand); color: #fff; box-shadow: var(--shadow-2); }",
 ".button.primary { background: var(--brand); color: var(--color-on-brand); box-shadow: var(--shadow-2); }"),
("box-shadow: 0 1px 2px rgba(20, 26, 71, .16), 0 2px 6px rgba(198, 40, 40, .26); }",
 "box-shadow: 0 1px 2px rgba(13, 20, 29, .16), 0 2px 6px rgba(182, 36, 56, .28); }"),
(".button.outlined { background: transparent; color: var(--brand); box-shadow: inset 0 0 0 1px #b9c3e8; }",
 ".button.outlined { background: transparent; color: var(--accent); box-shadow: inset 0 0 0 1px var(--color-border-brand); }"),
(".button.outlined:hover:not(:disabled) { background: var(--brand-soft); box-shadow: inset 0 0 0 1px var(--brand); }",
 ".button.outlined:hover:not(:disabled) { background: var(--brand-soft); box-shadow: inset 0 0 0 1px var(--brand-500); }"),
(".filters input:hover, .field input:hover, textarea:hover { border-color: #b3bdd6; }",
 ".filters input:hover, .field input:hover, textarea:hover { border-color: var(--sand-700); }"),
(".filters input:focus, .field input:focus, textarea:focus { outline: none; border-color: var(--brand); box-shadow: 0 0 0 3px #3f51b533; }",
 ".filters input:focus, .field input:focus, textarea:focus { outline: none; border-color: var(--color-border-focus); box-shadow: 0 0 0 3px rgba(207, 123, 0, .22); }"),
("tbody tr:hover { background: #f5f8fd; }",
 "tbody tr:hover { background: var(--brand-50); }"),
(".version { color: #33429f; background: var(--brand-soft); }",
 ".version { color: var(--accent); background: var(--brand-soft); }"),
("fill='%235f6885' d='M1 2h10L6 7z'", "fill='%234e5f73' d='M1 2h10L6 7z'"),
("dialog::backdrop { background: #141a477a; }",
 "dialog::backdrop { background: rgba(13, 20, 29, .5); }"),
("background: #1c2440; color: #fff; box-shadow: 0 8px 24px rgba(20, 26, 71, .28); }",
 "background: var(--navy-900); color: #fff; box-shadow: 0 8px 24px rgba(13, 20, 29, .30); }"),
(".text-button { min-height: 32px; padding: 3px 4px; margin-left: 8px; color: var(--brand); font-size: 14px; font-weight: 500; }",
 ".text-button { min-height: 32px; padding: 3px 4px; margin-left: 8px; color: var(--accent); font-size: 14px; font-weight: 500; }"),
("    .i-search { background-position: -600px 0; }",
 "    .i-search { background-position: -600px 0; }\n    /* 金色底上的图标（主按钮 / 当前导航项）：改用深色雪碧图，与 on-brand 深蓝文字一致（白图标在金色上仅 1.79:1） */\n    .button.primary .icon, .nav-item.current .icon { background-image: url(\"data:image/png;base64," + navy_b64 + "\"); }"),
]
for a, b in reps:
    n = s.count(a)
    if n != 1:
        print('!! count', n, 'for:', a[:70]); continue
    s = s.replace(a, b)
for hx in ['#3f51b5', '#3546a3', '#eaeefb', '#141a47', '#1e2761', '#cdd4e2', '#5f6885', '#33429f', '#c62828', '#a51f1f', '#fdecec', '#157a45', '#e6f6ee', '#93a4ff', '#6e7dd0', '#f5f8fd', '#b9c3e8', '#b3bdd6']:
    if hx in s.lower():
        print('   still:', hx)
open(DST, 'w', encoding='utf-8').write(s)
print('written', DST, len(s))
