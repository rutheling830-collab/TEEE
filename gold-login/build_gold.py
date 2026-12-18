# -*- coding: utf-8 -*-
"""Gold color system builder: ramps from the reference palette + semantic tokens + WCAG audit.
Outputs: 金色色彩方案.html / tokens.css / tokens.json
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'color-system'))
import build_palette as bp  # color math + purple tokens.css generator (reused for page css extraction)

fit, hex2lch, contrast, lum = bp.fit_lch, bp.hex2lch, bp.contrast, bp.lum

# ---------------- ramps ----------------
STEPS = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900]
STEPS11 = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]

GOLD_L = {50: .975, 100: .952, 200: .915, 300: .875, 400: .820, 500: .750, 600: .660, 700: .560, 800: .450, 900: .340}
SAND_L = {50: .975, 100: .955, 200: .935, 300: .885, 400: .813, 500: .72, 600: .62, 700: .52, 800: .42, 900: .32, 950: .24}
NAVY_L = {50: .975, 100: .95, 200: .90, 300: .82, 400: .72, 500: .60, 600: .48, 700: .39, 800: .347, 900: .264, 950: .19}
NAVY_PTS = [(.19, .020), (.264, .027), (.347, .037), (.39, .039), (.48, .038), (.60, .032),
            (.72, .022), (.82, .014), (.90, .008), (.95, .005), (.975, .003)]
FUNC_L = {50: .975, 100: .947, 200: .900, 300: .820, 400: .730, 500: .640,
          600: .542, 700: .465, 800: .380, 900: .290}

def func_ramp(anchor, steps_L, pin, e_dark=1.2):
    La, Ca, Ha = hex2lch(anchor)
    base = La * (1 - La)
    ramp = {}
    for s, L in steps_L.items():
        if s == pin:
            ramp[s] = anchor
            continue
        e = 0.85 if L > La else e_dark
        ramp[s] = fit(L, Ca * (((L * (1 - L)) / base) ** e), Ha)
    return ramp

def build_gold():
    r = func_ramp('#FFB162', GOLD_L, 400)
    r[400] = '#FFB162'
    return r

def build_sand():
    r = {}
    for s, L in SAND_L.items():
        C = min(0.055, max(0.008, 0.014 + (0.935 - L) * 0.082))
        r[s] = fit(L, C, 84.6)
    r[200] = '#EEE9DF'   # Palladian
    r[400] = '#C9C1B1'   # Oatmeal
    return r

def interp_navy_c(L):
    for (l1, c1), (l2, c2) in zip(NAVY_PTS, NAVY_PTS[1:]):
        if l1 <= L <= l2:
            t = (L - l1) / (l2 - l1)
            return c1 + (c2 - c1) * t
    return NAVY_PTS[-1][1]

def build_navy():
    r = {s: fit(L, interp_navy_c(L), 252.5) for s, L in NAVY_L.items()}
    r[800] = '#2C3B4D'   # Blue Fantastic
    r[900] = '#1B2632'   # Abyssal Anchorfish Blue
    return r

# status colours are IDENTICAL to the purple scheme (shared, not re-themed)
ANCHORS = {'success': '#00871C', 'warning': '#FAAD14', 'error': '#B62438', 'info': '#1A73D6'}

def build_clay():
    return func_ramp('#A35139', FUNC_L, 600, e_dark=1.25)

RAMPS = {
    'brand':   ('金色主色阶', 'Gold · 取自 Burning Flame', build_gold(), STEPS),
    'sand':    ('暖砂中性', 'Sand · 取自 Palladian / Oatmeal', build_sand(), STEPS11),
    'navy':    ('深海军蓝', 'Navy · 取自 Blue Fantastic / Abyssal', build_navy(), STEPS11),
    'clay':    ('陶土强调色', 'Clay · 取自 Truffle Trouble', build_clay(), STEPS),
    'success': bp.RAMPS['success'],
    'warning': bp.RAMPS['warning'],
    'error':   bp.RAMPS['error'],
    'info':    bp.RAMPS['info'],
}
PRIM_HEX = {'white': '#FFFFFF'}
for k, (_, _, ramp, _) in RAMPS.items():
    for s, h in ramp.items():
        PRIM_HEX[f'{k}-{s}'] = h

# ---------------- semantic ----------------
SEM_GROUPS = [
    ('背景 Background', [
        ('bg-page', 'sand-100', '页面最底层背景（暖米白）'),
        ('bg-surface', 'white', '卡片、面板、表格容器'),
        ('bg-subtle', 'sand-200', '表头、悬停行、弱强调填充（Palladian）'),
        ('bg-elevated', 'white', '弹层、下拉、气泡'),
        ('bg-disabled', 'sand-200', '禁用控件底色'),
        ('bg-inverse', 'navy-900', '反色块、Tooltip 底（Abyssal）'),
        ('overlay', 'rgba(13, 20, 29, 0.55)', '模态遮罩'),
    ]),
    ('文字 Text', [
        ('text-primary', 'navy-900', '标题、正文、关键数据（Abyssal）'),
        ('text-secondary', 'navy-700', '辅助说明、表头、导航'),
        ('text-tertiary', 'navy-600', '占位符、时间戳、弱提示'),
        ('text-disabled', 'navy-400', '禁用态文字'),
        ('text-inverse', 'white', '深色底上的文字'),
        ('text-brand', 'brand-800', '链接、可点击强调文字（古铜金）'),
    ]),
    ('边框 Border', [
        ('border-subtle', 'sand-300', '分割线、卡片描边'),
        ('border-default', 'sand-400', '常规描边、表格线（Oatmeal）'),
        ('border-strong', 'sand-600', '输入框、控件边界（≥3:1）'),
        ('border-brand', 'brand-600', '选中态、描边按钮（≥3:1）'),
        ('border-focus', 'brand-600', '聚焦环 Focus Ring（≥3:1）'),
    ]),
    ('品牌 Brand', [
        ('brand-default', 'brand-400', '主按钮、选中态填充（Burning Flame）'),
        ('brand-hover', 'brand-500', '主按钮悬停'),
        ('brand-active', 'brand-600', '主按钮按下'),
        ('brand-subtle', 'brand-50', '品牌浅底、选中行'),
        ('brand-subtle-hover', 'brand-100', '品牌浅底悬停'),
        ('on-brand', 'navy-900', '金色填充上的深色文字（Abyssal）'),
    ]),
    ('成功 Success', [
        ('success-solid', 'success-600', '成功实心按钮、Toast 底'),
        ('success-solid-hover', 'success-700', '成功实心悬停'),
        ('success-subtle', 'success-50', '成功标签、提示条底'),
        ('success-border', 'success-200', '成功提示条描边'),
        ('success-text', 'success-700', '成功提示文字'),
        ('success-icon', 'success-600', '成功图标（≥3:1）'),
        ('on-success', 'white', '成功实心上的文字'),
    ]),
    ('警告 Warning', [
        ('warning-solid', 'warning-600', '警告实心按钮、Toast 底（深橙）'),
        ('warning-solid-hover', 'warning-700', '警告实心悬停'),
        ('warning-subtle', 'warning-50', '警告标签、提示条底'),
        ('warning-border', 'warning-200', '警告提示条描边'),
        ('warning-text', 'warning-700', '警告提示文字'),
        ('warning-icon', 'warning-600', '警告图标（≥3:1）'),
        ('on-warning', 'white', '警告实心上的文字'),
    ]),
    ('错误 Error', [
        ('error-solid', 'error-600', '错误实心按钮、危险操作（Truffle）'),
        ('error-solid-hover', 'error-700', '错误实心悬停'),
        ('error-subtle', 'error-50', '错误标签、提示条底'),
        ('error-border', 'error-200', '错误提示条描边'),
        ('error-text', 'error-600', '错误提示文字'),
        ('error-icon', 'error-600', '错误图标'),
        ('on-error', 'white', '错误实心上的文字'),
    ]),
    ('信息 Info', [
        ('info-solid', 'info-600', '信息实心按钮、Toast 底'),
        ('info-solid-hover', 'info-700', '信息实心悬停'),
        ('info-subtle', 'info-50', '信息标签、提示条底'),
        ('info-border', 'info-200', '信息提示条描边'),
        ('info-text', 'info-700', '信息提示文字'),
        ('info-icon', 'info-600', '信息图标（≥3:1）'),
        ('on-info', 'white', '信息实心上的文字'),
    ]),
]

# status groups reuse the purple scheme verbatim (success / warning / error / info unchanged)
_STATUS_TITLES = ('成功 Success', '警告 Warning', '错误 Error', '信息 Info')
SEM_GROUPS = [g for g in SEM_GROUPS if g[0] not in _STATUS_TITLES]
SEM_GROUPS += [(t, rows) for t, rows in bp.SEM_GROUPS if t in _STATUS_TITLES]

DARK_MAP = {
    'bg-page': 'navy-950', 'bg-surface': 'navy-900', 'bg-subtle': 'navy-800',
    'bg-elevated': 'navy-800', 'bg-disabled': 'navy-800', 'bg-inverse': 'sand-50',
    'overlay': 'rgba(0, 0, 0, 0.65)',
    'text-primary': 'sand-50', 'text-secondary': 'sand-300', 'text-tertiary': 'sand-500',
    'text-disabled': 'navy-500', 'text-inverse': 'navy-900', 'text-brand': 'brand-300',
    'border-subtle': 'navy-800', 'border-default': 'navy-700', 'border-strong': 'navy-500',
    'border-brand': 'brand-400', 'border-focus': 'brand-400',
    'brand-default': 'brand-400', 'brand-hover': 'brand-300', 'brand-active': 'brand-200',
    'brand-subtle': 'brand-900', 'brand-subtle-hover': 'brand-800', 'on-brand': 'navy-900',
    'success-solid': 'success-600', 'success-solid-hover': 'success-700',
    'success-subtle': 'success-900', 'success-border': 'success-800',
    'success-text': 'success-300', 'success-icon': 'success-400', 'on-success': 'white',
    'warning-solid': 'warning-600', 'warning-solid-hover': 'warning-700',
    'warning-subtle': 'warning-900', 'warning-border': 'warning-800',
    'warning-text': 'warning-300', 'warning-icon': 'warning-300', 'on-warning': 'white',
    'error-solid': 'error-600', 'error-solid-hover': 'error-700',
    'error-subtle': 'error-900', 'error-border': 'error-800',
    'error-text': 'error-300', 'error-icon': 'error-300', 'on-error': 'white',
    'info-solid': 'info-600', 'info-solid-hover': 'info-700',
    'info-subtle': 'info-900', 'info-border': 'info-800',
    'info-text': 'info-300', 'info-icon': 'info-300', 'on-info': 'white',
}

for _k in list(DARK_MAP):
    if _k.startswith(('success-', 'warning-', 'error-', 'info-', 'on-success', 'on-warning', 'on-error', 'on-info')):
        DARK_MAP[_k] = bp.DARK_MAP[_k]

SEM_LIGHT = {k: ref for _, rows in SEM_GROUPS for k, ref, _ in rows}
SEM_DARK = {k: DARK_MAP[k] for k in SEM_LIGHT}
USAGE = {k: u for _, rows in SEM_GROUPS for k, _, u in rows}

def resolve(theme, key):
    ref = (SEM_LIGHT if theme == 'light' else SEM_DARK)[key]
    return PRIM_HEX.get(ref, ref)

# ---------------- audit ----------------
AUDIT_SPEC = bp.AUDIT_SPEC

COUNTER_EXAMPLES = [
    ('白字 / 警告锚点色', '#FFFFFF', '#FAAD14', 4.5, '白字仅 1.90:1，且琥珀色无论怎么调都到不了 4.5 → 警告实心改用 on-warning 深色字（7.52:1）'),
    ('白字 / 金色锚点色', '#FFFFFF', '#FFB162', 4.5, '金色明度高，白字仅 1.79:1 → 金色实心改配深色字 on-brand（navy-900 #1B2632，8.55:1）'),
]

def build_audit():
    rows = []
    for theme, label, fg, bg, need in AUDIT_SPEC:
        f, b = resolve(theme, fg), resolve(theme, bg)
        ratio = contrast(f, b)
        ok = ratio >= need
        grade = 'AAA' if (ok and ratio >= 7) else ('AA' if ok else 'FAIL')
        rows.append(dict(theme=theme, label=label, fg_name=fg, bg_name=bg, fg=f, bg=b,
                         need=need, ratio=round(ratio, 2), ok=ok, grade=grade))
    for label, f, b, need, note in COUNTER_EXAMPLES:
        rows.append(dict(theme='counter', label=label, fg_name='', bg_name='', fg=f, bg=b,
                         need=need, ratio=round(contrast(f, b), 2), ok=False, grade='N/A', note=note))
    return rows

# ---------------- tokens.css ----------------
def gen_css():
    L = []
    L.append('/* ============================================================')
    L.append('   Design Tokens · Gold Color System  v1.0')
    L.append('   Primitive -> Semantic (product code uses this layer only) -> Component')
    L.append('   Auto-generated by build_gold.py, do not edit values by hand.')
    L.append('   ============================================================ */')
    L.append('')
    L.append('/* ---------- 1. Primitive: raw palette ---------- */')
    L.append(':root {')
    L.append('  --white: #FFFFFF;')
    comments = {
        'brand': 'gold (anchor 400 = #FFB162 Burning Flame; pairs with dark ink, never white)',
        'sand': 'warm sand neutral (200 = #EEE9DF Palladian, 400 = #C9C1B1 Oatmeal)',
        'navy': 'deep navy neutral (800 = #2C3B4D Blue Fantastic, 900 = #1B2632 Abyssal)',
        'clay': 'clay accent (600 = #A35139 Truffle Trouble; charts / decoration only, never a status colour)',
        'success': 'success (same as purple scheme; anchor 600 = #00871C)',
        'warning': 'warning (same as purple scheme; anchor 300 = #FAAD14, pairs with dark ink)',
        'error': 'error (same as purple scheme; anchor 600 = #B62438)',
        'info': 'info (same as purple scheme; anchor 600 = #1A73D6)',
    }
    for k in ['brand', 'sand', 'navy', 'clay', 'success', 'warning', 'error', 'info']:
        ramp, steps = RAMPS[k][2], RAMPS[k][3]
        L.append(f'  /* {comments[k]} */')
        L.append('  ' + ' '.join(f'--{k}-{s}: {ramp[s].lower()};' for s in steps))
    L.append('}')
    L.append('')
    L.append('/* ---------- 2. Semantic tokens (light) ---------- */')
    L.append(':root {')
    for title, rows in SEM_GROUPS:
        L.append(f'  /* {title} */')
        for key, ref, _ in rows:
            val = f'var(--{ref})' if ref in PRIM_HEX else ref
            L.append(f'  --color-{key}: {val};')
    L.append('}')
    L.append('')
    L.append('/* ---------- 2b. Semantic tokens (dark) ---------- */')
    L.append('[data-theme="dark"] {')
    for title, rows in SEM_GROUPS:
        L.append(f'  /* {title} */')
        for key, _, _ in rows:
            ref = DARK_MAP[key]
            val = f'var(--{ref})' if ref in PRIM_HEX else ref
            L.append(f'  --color-{key}: {val};')
    L.append('}')
    L.append('')
    L.append('/* ---------- 3. Component tokens (optional) ---------- */')
    L.append(':root {')
    L.append('  --button-primary-bg: var(--color-brand-default);')
    L.append('  --button-primary-bg-hover: var(--color-brand-hover);')
    L.append('  --button-primary-fg: var(--color-on-brand);')
    L.append('  --button-danger-bg: var(--color-error-solid);')
    L.append('  --button-danger-fg: var(--color-on-error);')
    L.append('  --input-bg: var(--color-bg-surface);')
    L.append('  --input-fg: var(--color-text-primary);')
    L.append('  --input-placeholder: var(--color-text-tertiary);')
    L.append('  --input-border: var(--color-border-strong);')
    L.append('  --input-border-focus: var(--color-border-focus);')
    L.append('  --input-border-error: var(--color-error-solid);')
    L.append('}')
    return '\n'.join(L) + '\n'

def gen_json(audit):
    data = {
        'name': 'Gold Color System v1.0',
        'primitive': {k: {str(s): RAMPS[k][2][s] for s in RAMPS[k][3]} for k in RAMPS},
        'semantic': {
            'light': {k: {'value': resolve('light', k), 'ref': SEM_LIGHT[k], 'usage': USAGE[k]} for k in SEM_LIGHT},
            'dark': {k: {'value': resolve('dark', k), 'ref': SEM_DARK[k], 'usage': USAGE[k]} for k in SEM_LIGHT},
        },
        'audit': audit,
    }
    return json.dumps(data, ensure_ascii=False, indent=2)

# ---------------- html ----------------
def txt_on(hex_color):
    return '#FFFFFF' if lum(hex_color) < 0.42 else '#17161F'

def ramp_html():
    meta = {
        'brand': ('金色主色阶', '锚点 #FFB162（Burning Flame）位于 400，明度高，白字只有 1.79:1，所以金色实心一律配深色字 on-brand（Abyssal #1B2632，8.55:1）；链接与文字用 800 古铜金。'),
        'sand': ('暖砂中性', '取自 Palladian #EEE9DF（200 档）与 Oatmeal #C9C1B1（400 档），在 84.6° 暖色相上延伸成 11 档：浅端做页面底 / 表头，深端做输入框边框与描边。'),
        'navy': ('深海军蓝', '取自 Blue Fantastic #2C3B4D（800 档）与 Abyssal Anchorfish Blue #1B2632（900 档），在 252.5° 冷色相上延伸 11 档：800 做顶栏、900 做侧栏与正文墨色，暗色主题也由它承担。'),
        'clay': ('陶土强调色', 'Truffle Trouble #A35139 保留为辅助强调色（600 档，白字 5.54:1），用于图表第二系列、插画与装饰渐变；不承担错误 / 危险语义，避免与 error-600 混淆。'),
        'success': ('成功色阶', '与紫色方案完全一致：锚点 #00871C 位于 600，白字 4.69:1，锚点即实心按钮与图标色；500 为浅一档的图形 / 装饰色。'),
        'warning': ('警告色阶', '与紫色方案完全一致：锚点 #FAAD14 位于 300（明度高），实心配深色字 warning-900（7.52:1），文字用 700、图标用 500。'),
        'error': ('错误色阶', '与紫色方案完全一致：锚点 #B62438 位于 600，白字 6.37:1，实心按钮、文字、图标三用皆可。'),
        'info': ('信息色阶', '与紫色方案完全一致：锚点 #1A73D6 位于 600（由 #2178DB 加深，白字 4.40 → 4.70），实心与图标直接用，文字用 700。'),
    }
    out = []
    for k in ['brand', 'sand', 'navy', 'clay', 'success', 'warning', 'error', 'info']:
        title, desc = meta[k]
        ramp, steps = RAMPS[k][2], RAMPS[k][3]
        cells = []
        for s in steps:
            hx = ramp[s]
            cells.append(
                f'<button class="swatch" type="button" data-copy="{hx}" title="点击复制 {hx}">'
                f'<span class="swatch-color" style="background:{hx};color:{txt_on(hx)}"><span class="swatch-step">{s}</span></span>'
                f'<span class="swatch-hex">{hx}</span></button>')
        out.append(f'''<div class="ramp">
  <div class="ramp-head"><div><h3>{title} <span class="ramp-key">{k}</span></h3><p>{desc}</p></div>
  <div class="ramp-anchor">{len(steps)} 阶</div></div>
  <div class="swatches">{''.join(cells)}</div>
</div>''')
    return '\n'.join(out)

def semantic_html():
    out = []
    for title, rows in SEM_GROUPS:
        trs = []
        for key, _, usage in rows:
            lh, dh = resolve('light', key), resolve('dark', key)
            lref, dref = SEM_LIGHT[key], SEM_DARK[key]
            def cell(hx, ref):
                sub = f'<span class="val-ref">{ref}</span>' if ref in PRIM_HEX else '<span class="val-ref">literal</span>'
                return (f'<td class="val-cell" data-copy="{hx}" title="点击复制 {hx}">'
                        f'<span class="val"><i class="dot" style="background:{hx}"></i><code>{hx}</code></span>{sub}</td>')
            trs.append(f'<tr><td class="tok"><code>--color-{key}</code></td>{cell(lh, lref)}{cell(dh, dref)}<td class="usage">{usage}</td></tr>')
        out.append(f'<tbody>\n<tr class="group-row"><td colspan="4">{title}</td></tr>\n{"".join(trs)}\n</tbody>')
    return '\n'.join(out)

def audit_html(audit):
    def badge(r):
        if r['theme'] == 'counter':
            return '<span class="badge-status fail">未通过 · 已规避</span>'
        if r['grade'] == 'AAA':
            return '<span class="badge-status pass">通过 · AAA</span>'
        if r['grade'] == 'AA':
            return '<span class="badge-status pass">通过 · AA</span>'
        return '<span class="badge-status fail">未通过</span>'
    groups = [('light', '亮色主题 · Light'), ('dark', '暗色主题 · Dark'), ('counter', '反例 · 已规避的错误用法')]
    out = []
    for g, gname in groups:
        trs = []
        for r in [x for x in audit if x['theme'] == g]:
            combo = (f'<span class="pair"><i style="background:{r["fg"]}"></i><i style="background:{r["bg"]}"></i></span>'
                     f'<span class="pair-text"><code>{r["fg"]}</code> on <code>{r["bg"]}</code></span>')
            note = f'<div class="audit-note">{r["note"]}</div>' if r.get('note') else ''
            trs.append(f'<tr class="{"counter-row" if g == "counter" else ""}"><td class="scene">{r["label"]}{note}</td><td>{combo}</td><td class="need">≥ {r["need"]}:1</td><td class="ratio">{r["ratio"]:.2f} : 1</td><td>{badge(r)}</td></tr>')
        out.append(f'<tbody><tr class="group-row"><td colspan="5">{gname}</td></tr>{"".join(trs)}</tbody>')
    return '\n'.join(out)

REF_MAP = [
    ('Burning Flame', '#FFB162', '--brand-400', 'brand-400', '品牌主色：主按钮 / 选中态 / 当前导航，配深色字'),
    ('Truffle Trouble', '#A35139', '--clay-600', 'clay-600', '辅助强调色：图表第二系列 / 插画 / 装饰，不用于状态语义'),
    ('Blue Fantastic', '#2C3B4D', '--navy-800', 'navy-800', '顶栏背景 / 次要文字 / 暗色主题卡片'),
    ('Abyssal Anchorfish Blue', '#1B2632', '--navy-900', 'navy-900', '侧栏背景 / 正文墨色 / 金色底上的文字'),
    ('Palladian', '#EEE9DF', '--sand-200', 'sand-200', '表头、弱强调填充、禁用底'),
    ('Oatmeal', '#C9C1B1', '--sand-400', 'sand-400', '常规描边、表格线、分割线'),
]

def mapping_html():
    trs = []
    for name, hx, tok, key, note in REF_MAP:
        nh = PRIM_HEX[key]
        trs.append(f'<tr><td><b>{name}</b><div class="val-ref" style="margin-left:0">{hx}</div></td>'
                   f'<td class="val-cell"><span class="val"><i class="dot" style="background:{hx}"></i><code>{hx}</code></span></td>'
                   f'<td class="arrow">→</td><td><code>{tok}</code></td>'
                   f'<td class="val-cell"><span class="val"><i class="dot" style="background:{nh}"></i><code>{nh}</code></span></td>'
                   f'<td class="usage">{note}</td></tr>')
    trs.append('<tr><td colspan="6" class="usage">功能状态色不随金色主题变化，与紫色方案完全相同：成功 #00871C（success-600）· 警告 #FAAD14（warning-300，实心配深色字）· 错误 #B62438（error-600）· 信息 #1A73D6（info-600），色阶与语义映射直接复用；其余色阶为参考色锚点向浅 / 深两侧延伸的插值结果。</td></tr>')
    return '\n'.join(trs)

def gen_html(audit, page_css, js):
    pass_n = sum(1 for r in audit if r['theme'] != 'counter' and r['ok'])
    aaa_n = sum(1 for r in audit if r['theme'] != 'counter' and r['ok'] and r['grade'] == 'AAA')
    cnt_n = sum(1 for r in audit if r['theme'] == 'counter')
    total_sw = sum(len(RAMPS[k][3]) for k in RAMPS)

    ref_cards = [
        ('Burning Flame · 金色', '#FFB162', 'gold-400 · 深字 8.55 : 1 ✓', '品牌主色 / 主按钮'),
        ('Truffle Trouble · 陶土', '#A35139', 'clay-600 · 白字 5.54 : 1 ✓', '辅助强调色 / 图表装饰'),
        ('Blue Fantastic · 蓝灰', '#2C3B4D', 'navy-800 · 白字 11.41 : 1 ✓', '顶栏 / 次要文字'),
        ('Abyssal Anchorfish · 深蓝', '#1B2632', 'navy-900 · 白字 15.33 : 1 ✓', '侧栏 / 正文墨色'),
        ('Palladian · 米白', '#EEE9DF', 'sand-200 · 深字 12.67 : 1 ✓', '表头 / 弱强调底'),
        ('Oatmeal · 燕麦灰', '#C9C1B1', 'sand-400 · 深字 8.57 : 1 ✓', '常规描边 / 分割线'),
    ]
    add_cards = [
        ('成功 Success · 与紫色方案一致', '#00871C', 'success-600 · 白字 4.69 : 1 ✓', '实心按钮 / 图标'),
        ('警告 Warning · 与紫色方案一致', '#FAAD14', 'warning-300 · 深字 7.52 : 1 ✓', '琥珀底配深色字'),
        ('错误 Error · 与紫色方案一致', '#B62438', 'error-600 · 白字 6.37 : 1 ✓', '危险操作 / 报错'),
        ('信息 Info · 与紫色方案一致', '#1A73D6', 'info-600 · 白字 4.70 : 1 ✓', '提示 / 进行中'),
    ]
    def cards(items, cls=''):
        return ''.join(
            f'<div class="anchor-card"><div class="anchor-swatch" style="background:{hx};color:{txt_on(hx)}"><span class="anchor-hex">{hx}</span></div>'
            f'<div class="anchor-body"><div class="anchor-name">{name}</div><div class="anchor-note">{ct} · {note}</div></div></div>'
            for name, hx, ct, note in items)

    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>金色色彩方案 · Gold Color System v1.0</title>
<style>
{gen_css()}
{page_css}
.anchor-grid.g6 {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }}
.anchor-grid.g4 {{ grid-template-columns: repeat(4, minmax(0, 1fr)); }}
@media (max-width: 900px) {{ .anchor-grid.g6, .anchor-grid.g4 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} }}
@media (max-width: 560px) {{ .anchor-grid.g6, .anchor-grid.g4 {{ grid-template-columns: 1fr; }} }}
</style>
</head>
<body>
<div class="page">
  <header class="topbar">
    <div class="brand"><span class="brand-mark"></span>Gold Color System <small>v1.0 · Design Tokens</small></div>
    <div class="seg" role="group" aria-label="主题切换">
      <button type="button" data-theme-btn="light" aria-pressed="true">亮色</button>
      <button type="button" data-theme-btn="dark" aria-pressed="false">暗色</button>
    </div>
  </header>

  <section class="hero" style="padding-top:28px">
    <p class="eyebrow">Design Tokens / Color / Gold</p>
    <h1>金色色彩方案</h1>
    <p class="lead">基于参考图的 6 个色值：暖米白与燕麦灰做底、深海军蓝做框架与墨色、Burning Flame 金做主色、Truffle 陶土做辅助强调色；成功 / 警告 / 错误 / 信息四种状态色与紫色方案完全一致、不随主题变化；共 {total_sw} 个色值的 OKLCH 色阶与亮 / 暗两套语义 Token，全部组合经 WCAG 2.1 校验。</p>
    <div class="hero-chips">
      <span class="chip"><i></i>8 组色阶 · {total_sw} 个色值</span>
      <span class="chip"><i></i>{len(SEM_LIGHT)} 个语义 Token</span>
      <span class="chip"><i></i>亮 / 暗双主题</span>
      <span class="chip"><i></i>{pass_n} 项通过 WCAG AA · {aaa_n} 项达 AAA</span>
    </div>
  </section>

  <section id="anchors">
    <div class="sec-head"><span class="sec-num">01</span><h2>参考色板 → 锚点</h2></div>
    <p class="sec-desc">参考图 6 个色值全部保留原样，各自落到色阶中最贴合其明度的一档，再向两侧延伸。下面每张卡片标注了它在新体系里的档位与实测对比度。</p>
    <div class="anchor-grid g6">{cards(ref_cards)}</div>
    <div class="sec-head" style="margin-top:26px"><span class="sec-num">+4</span><h2 style="font-size:16px">功能状态色（与紫色方案一致，不随主题变化）</h2></div>
    <p class="sec-desc">成功 / 警告 / 错误 / 信息四色直接复用紫色方案的锚点、色阶与语义映射，金色方案只改品牌色与中性色，避免同一产品里两套主题的状态语义漂移。</p>
    <div class="anchor-grid g4">{cards(add_cards)}</div>
  </section>

  <section id="ramps">
    <div class="sec-head"><span class="sec-num">02</span><h2>色阶</h2></div>
    <p class="sec-desc">数字越大越深（50 最浅 → 900 最深），点击任意色块复制色值。主色是金（400 = Burning Flame），中性色分成暖砂（浅端）与海军蓝（深端）两条。</p>
    {ramp_html()}
  </section>

  <section id="semantic">
    <div class="sec-head"><span class="sec-num">03</span><h2>语义 Token</h2></div>
    <p class="sec-desc">业务代码只引用这一层：亮色与暗色共用同一套 Token 名，切换主题只替换映射，不改组件。点击色值可复制。</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:26%">Token</th><th style="width:17%">亮色 Light</th><th style="width:17%">暗色 Dark</th><th>用途</th></tr></thead>
        {semantic_html()}
      </table>
    </div>
  </section>

  <section id="preview">
    <div class="sec-head"><span class="sec-num">04</span><h2>实时预览</h2></div>
    <p class="sec-desc">以下组件只使用语义 Token，点击右上角切换亮 / 暗主题即可验证两套映射。注意金色按钮用的是深色字，不是白字。</p>
    <div class="preview-grid">
      <div class="card pcard">
        <h4>按钮 Buttons</h4>
        <div class="prow">
          <button class="btn btn-primary" type="button">主要操作</button>
          <button class="btn btn-outline" type="button">次要操作</button>
          <button class="btn btn-warning" type="button">警告操作</button>
          <button class="btn btn-danger" type="button">危险操作</button>
          <button class="btn btn-primary" type="button" disabled>禁用</button>
        </div>
        <hr class="divider">
        <div class="prow"><a class="link" href="javascript:void(0)">查看全部订单 →</a><span class="type-t" style="margin:0">text-brand = gold-800 古铜金</span></div>
      </div>

      <div class="card pcard">
        <h4>表单 Inputs</h4>
        <div class="pcol">
          <div class="field"><input class="input" placeholder="请输入项目名称"><span class="field-msg ok">默认态：border-strong sand-600 + text-tertiary 占位符</span></div>
          <div class="field"><input class="input is-focus" value="Q4 增长复盘"><span class="field-msg ok">聚焦态：border-focus gold-600 + 3px 聚焦环</span></div>
          <div class="field"><input class="input is-error" value="not-an-email"><span class="field-msg">邮箱格式不正确，请检查后重试</span></div>
        </div>
      </div>

      <div class="card pcard">
        <h4>标签与状态 Badges</h4>
        <div class="prow">
          <span class="badge badge-brand"><i></i>品牌</span>
          <span class="badge badge-success"><i></i>已通过</span>
          <span class="badge badge-warning"><i></i>待审核</span>
          <span class="badge badge-error"><i></i>已驳回</span>
          <span class="badge badge-info"><i></i>处理中</span>
          <span class="badge badge-neutral"><i></i>草稿</span>
        </div>
        <hr class="divider">
        <h4 style="margin-bottom:10px">提示条 Alerts</h4>
        <div class="pcol" style="gap:8px">
          <div class="alert alert-success"><i></i><div><b>保存成功</b>配置已同步到全部节点。</div></div>
          <div class="alert alert-warning"><i></i><div><b>额度即将用尽</b>本月剩余 8%，建议尽快升级。</div></div>
          <div class="alert alert-error"><i></i><div><b>支付失败</b>银行卡余额不足，请更换支付方式。</div></div>
          <div class="alert alert-info"><i></i><div><b>版本更新</b>v2.4 已发布，包含 6 项体验优化。</div></div>
        </div>
      </div>

      <div class="card pcard">
        <h4>文字层级与数据 Typography</h4>
        <p class="type-h">季度营收总览</p>
        <p class="type-b">正文 text-primary：Abyssal 深蓝墨色，对比度 15.3 : 1。</p>
        <p class="type-s">次要 text-secondary：用于辅助说明、表头与导航分组。</p>
        <p class="type-t">辅助 text-tertiary：用于占位符、时间戳与弱提示。</p>
        <p class="type-d">禁用 text-disabled：仅用于不可操作状态。</p>
        <hr class="divider">
        <div class="stat-row">
          <div class="stat"><span>本月新增</span><strong>1,284<em class="down">↑ 12.4%</em></strong></div>
          <div class="stat"><span>退款率</span><strong>2.1%<em class="up">↑ 0.6%</em></strong></div>
          <div class="stat"><span>待处理</span><strong>36<em style="color:var(--color-text-tertiary)">· 今日</em></strong></div>
        </div>
      </div>
    </div>
  </section>

  <section id="audit">
    <div class="sec-head"><span class="sec-num">05</span><h2>对比度与可用性校验</h2></div>
    <p class="sec-desc">按 WCAG 2.1 计算相对亮度对比度：正文文字 ≥ 4.5 : 1（AA），大字号 / 图标 / 控件边界 ≥ 3 : 1（1.4.11 非文本对比）。</p>
    <div class="audit-summary">
      <span class="sum-pill sum-pass">✓ {pass_n} 项通过 AA（其中 {aaa_n} 项达 AAA）</span>
      <span class="sum-pill sum-fail">✕ {cnt_n} 个反例已识别并规避</span>
      <span class="sum-pill sum-info">共 {pass_n + cnt_n} 组校验</span>
    </div>
    <div class="table-wrap">
      <table class="audit-table">
        <thead><tr><th style="width:26%">场景</th><th style="width:24%">前景 / 背景</th><th style="width:11%">要求</th><th style="width:13%">实测</th><th>结果</th></tr></thead>
        {audit_html(audit)}
      </table>
    </div>
    <div class="notes">
      <div class="card note-card"><h5>金色为什么不配白字</h5><p>Burning Flame #FFB162 明度高（L=0.82），白字只有 1.79 : 1；悬停态 #F69300 也只有 2.31 : 1。所以金色实心统一配 on-brand 深蓝字 #1B2632（8.55 / 6.64 : 1），这也和参考图里「金 + 深蓝」的搭配一致。状态色里只有警告需要同样的处理。</p></div>
      <div class="card note-card"><h5>一套中性色拆成两条</h5><p>参考图里浅色是暖的（Palladian / Oatmeal，84.6°），深色是冷的（Blue Fantastic / Abyssal，252°）。硬塞进一条灰阶会在中间发浑，所以拆成 sand（浅端做底与描边）和 navy（深端做文字与深色框架）两条，各 11 档。</p></div>
      <div class="card note-card"><h5>暗色不是简单反转</h5><p>暗色以 navy-950 为页面底、navy-900 为卡片，文字换成暖砂浅色 sand-50；主按钮仍是金底深字（brand-400 + navy-900），悬停反而更亮（brand-300）；状态色浅底统一用 900 档、文字用 300 档，警告仍是琥珀底 + 深色字。</p></div>
    </div>
  </section>

  <section id="mapping">
    <div class="sec-head"><span class="sec-num">06</span><h2>参考色板映射</h2></div>
    <p class="sec-desc">参考图 6 个色值 → 新体系档位，色值本身一个都没改，只是补齐了它们之间的空档并赋予语义。</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>参考色名</th><th>参考色值</th><th></th><th>新 Token</th><th>色阶色值</th><th>语义用途</th></tr></thead>
        <tbody>{mapping_html()}</tbody>
      </table>
    </div>
  </section>

  <footer>
    <span>Gold Color System v1.0 · 由 build_gold.py 生成，数值请勿手改</span>
    <span>交付文件：<code>tokens.css</code> · <code>tokens.json</code> · <code>金色色彩方案.html</code></span>
  </footer>
</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>{js}</script>
</body>
</html>'''
    return html

def extract_page_assets():
    """Reuse the token-driven page CSS + JS from the purple spec page."""
    src = open(os.path.join(ROOT, 'color-system', '紫色色彩方案.html'), encoding='utf-8').read()
    style = re.search(r'<style>\n(.*?)\n</style>', src, re.S).group(1)
    purple_tokens = bp.gen_css()
    assert style.startswith(purple_tokens), 'unexpected style layout'
    page_css = style[len(purple_tokens):]
    js = re.search(r'<script>(.*?)</script>', src, re.S).group(1)
    return page_css, js

if __name__ == '__main__':
    audit = build_audit()
    page_css, js = extract_page_assets()
    with open(os.path.join(HERE, 'tokens.css'), 'w', encoding='utf-8') as f:
        f.write(gen_css())
    with open(os.path.join(HERE, 'tokens.json'), 'w', encoding='utf-8') as f:
        f.write(gen_json(audit))
    with open(os.path.join(HERE, '金色色彩方案.html'), 'w', encoding='utf-8') as f:
        f.write(gen_html(audit, page_css, js))
    bad = [r for r in audit if r['theme'] != 'counter' and not r['ok']]
    print('audit rows:', len(audit), '| failed:', len(bad))
    for r in bad:
        print('  FAIL', r['theme'], r['label'], r['fg'], r['bg'], r['ratio'], 'need', r['need'])
    for k in RAMPS:
        print(k, ' '.join(f'{s}:{RAMPS[k][2][s]}' for s in RAMPS[k][3]))
