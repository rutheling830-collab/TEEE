"""Build V1.10 color outputs from tokens.json. Python 3, standard library only.
Run: python build_gold.py   or   python build_gold.py --check
Does not modify tokens.json, Demo, Git or deployment.
"""
import argparse
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REF = re.compile(r'var\(--([\w-]+)\)')

def read(name):
    return (ROOT / name).read_text(encoding='utf-8')

def block(selector, values):
    return selector + ' {\n' + ''.join(f'  --{k}: {v};\n' for k,v in values.items()) + '}\n'

def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'Duplicate JSON key: {key}')
        result[key] = value
    return result

def channels(t):
    value=t["primitive"]["brand-400"]
    return {"brand-400-rgb": ",".join(str(int(value[i:i+2],16)) for i in (1,3,5))}

def load():
    t = json.loads(read('tokens.json'), object_pairs_hook=unique)
    raw = t['primitive'] | t['business'] | t.get('fixed', {})
    light, dark = t['semantic']['light'], t['semantic']['dark']
    components = t['component']
    names = list(t['primitive']) + list(t['business']) + list(t.get('fixed', {})) + list(light) + list(components)
    if len(set(names)) != len(names): raise ValueError('Duplicate CSS variable')
    if not set(dark) <= set(light): raise ValueError('Unknown dark semantic key')
    if set(light) - set(dark) != set(t['policy']['dark_inherits_light']):
        raise ValueError('Dark inheritance metadata out of date')
    if set(t['usage']) != set(light): raise ValueError('Semantic usage metadata out of date')
    for name, val in raw.items():
        if not re.fullmatch(r'#[0-9A-Fa-f]{6}', val): raise ValueError(f'Invalid primitive: {name}')
    for theme in [light, light | dark]:
        all_values = raw | channels(t) | theme | components
        def visit(k, seen):
            if k in seen: raise ValueError(f'Cyclic reference: {k}')
            if k not in all_values: raise ValueError(f'Unresolved variable: {k}')
            for dep in REF.findall(all_values[k]): visit(dep, seen | {k})
        for k in all_values: visit(k, set())
    return t

def render(t):
    prim, business = t['primitive'], t['business'] | t.get('fixed', {})
    light, dark = t['semantic']['light'], t['semantic']['dark']
    components = t['component']
    css = ('/* GENERATED from tokens.json — do not edit colors here. */\n' +
           block(':root', prim | business | channels(t) | light) + '\n' +
           block('[data-theme="dark"]', dark) + '\n' + block(':root', components))
    # Keep the original dimension, font and spacing declarations separate from color.
    def with_layout(old):
        root = "\n".join(re.findall(r":root\s*\{([^}]+)\}", old))
        layout = {k:v for k,v in re.findall(r'--([\w-]+):\s*([^;]+);', root)
                  if not k.startswith('color-') and k not in prim and k not in business and k not in components and k not in channels(t)}
        return css + '\n/* Foundations layout (not color tokens) */\n' + block(':root', layout)
    def change_style(match): return '<style id="tokens">'+with_layout(match.group(1))+'</style>'
    h = re.sub(r'<style id="tokens">(.*?)</style>', change_style, read('Foundations.html'), count=1, flags=re.S)
    h = re.sub(r'const original=\{.*?\}, changes=', lambda _: 'const original='+json.dumps(prim,separators=(',',':'))+', changes=',h,count=1,flags=re.S)
    # Swatches: currently existing palette cells; new primitive groups require new swatch layout.
    h = re.sub(r'(data-token="([\w-]+)"[^>]*><span>[^<]+</span><code>)[^<]+',lambda m:m[1]+prim[m[2]],h)
    def desc(v):
        r = REF.fullmatch(v)
        return (r[1], (prim | business).get(r[1],'')) if r else (v,'')
    esc = html.escape
    def cell(v, inherited=False):
        name,hx = desc(v)
        suffix = '（继承浅色，待验证）' if inherited else ''
        hexpart = f'<small class="hex" data-hex="{esc(name)}">{esc(hx)}</small>' if hx and name in prim else ''
        return f'<td><span class="color-dot" style="background:{esc(v,quote=True)}"></span><code>{esc(name+suffix)}</code>{hexpart}</td>'
    rows = ''.join(f'<tr><td>--{k}</td>{cell(v)}{cell(dark.get(k,v),k not in dark)}<td>{esc(t["usage"][k])}</td></tr>' for k,v in light.items())
    h = re.sub(r'(<section id="s1">.*?<tbody>).*?(</tbody>)',lambda m:m[1]+rows+m[2],h,count=1,flags=re.S)
    # Historical Figma measurements are a V10 snapshot, not current theme data.
    h = h.replace('<tr><td>表头</td><td>#EEE9DF</td><td>bg-subtle；Figma 已调整</td></tr>','<tr><td>表头</td><td>#F5F7F9</td><td>table-header；V1.10 最新修订</td></tr>')
    h = h.replace('Frame 实测差异与校验','Frame 实测差异与校验（V10 基线快照）') if 'Frame 实测差异与校验（V10 基线快照）' not in h else h
    md = read('Foundations.md')
    md = re.sub(r'```css\n(.*?)```',lambda m:'```css\n'+with_layout(m[1])+'```',md,count=1,flags=re.S)
    for group in ('brand','sand','navy','clay','success','warning','error','info'):
        vals=' · '.join(f'{k.split("-")[-1]} {v}' for k,v in prim.items() if k.startswith(group+'-'))
        md=re.sub(r'(?m)^\| '+group+r' \| [^|]+ \|',lambda _: f'| {group} | {vals} |',md,count=1)
    def md_cell(v):
        name,hx=desc(v)
        return name+(' · '+hx if hx else '')
    mdrows='\n'.join(f'| --{k} | {md_cell(v)} | {md_cell(dark.get(k,v))}'+('（继承浅色，待验证）' if k not in dark else '')+f' | {t["usage"][k]} |' for k,v in light.items())
    md=re.sub(r'(?m)^\| --color-[^\n]+(?:\n\| --color-[^\n]+)*',lambda _:mdrows,md,count=1)
    md=md.replace('| 表头 | #EEE9DF | bg-subtle；Figma 已调整 |','| 表头 | #F5F7F9 | table-header；V1.10 最新修订 |')
    md=md.replace('## Frame 实测差异与校验\n','## Frame 实测差异与校验（V10 基线快照）\n')
    return {'tokens.css':css,'Foundations.html':h,'Foundations.md':md}

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--check',action='store_true'); args=parser.parse_args()
    result=render(load())
    changed=[k for k,v in result.items() if not (ROOT/k).exists() or read(k)!=v]
    if args.check:
        if changed: raise SystemExit('Out of sync: '+', '.join(changed))
        print('OK: tokens.css and Foundations are in sync')
    else:
        for k in changed: (ROOT/k).write_text(result[k],encoding='utf-8',newline='\n')
        print('Generated: '+', '.join(changed))

if __name__ == '__main__': main()
