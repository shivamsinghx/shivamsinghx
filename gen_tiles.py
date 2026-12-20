"""Icons in the style of shadcn.io's brand tiles: a dark rounded tile with a faint border,
an inner rim and a white mark. Marks come from shadcn.io's own brand logos, Simple Icons
and Lucide (both listed in shadcn.io's icon libraries)."""
import re, os
SRC = '/home/claude/iconsrc'
OUT = '/home/claude/profile2/assets/icons'
os.makedirs(OUT, exist_ok=True)
SI = f'{SRC}/node_modules/simple-icons/icons'
LU = f'{SRC}/node_modules/lucide-static/icons'
SH = f'{SRC}/shadcn'

ICONS = {
    # tech stack
    'typescript': ('si', 'typescript'), 'javascript': ('si', 'javascript'), 'react': ('si', 'react'),
    'nextjs': ('si', 'nextdotjs'), 'nodejs': ('si', 'nodedotjs'), 'express': ('si', 'express'),
    'python': ('si', 'python'), 'aws': ('sh', 'aws'), 'html': ('si', 'html5'), 'css': ('si', 'css'),
    'tailwind': ('si', 'tailwindcss'), 'git': ('si', 'git'), 'github': ('sh', 'github'), 'vercel': ('sh', 'vercel'),
    # contact
    'linkedin': ('sh', 'linkedin'), 'x': ('sh', 'x'), 'mail': ('lu', 'mail'),
    # sections
    'about': ('lu', 'user'), 'stack': ('lu', 'layers'), 'apps': ('lu', 'layout-grid'),
    'stats': ('lu', 'chart-column'), 'contact': ('lu', 'message-circle'),
    # projects
    'finboard': ('lu', 'chart-line'), 'drawnix': ('lu', 'pencil'), 'skillsync': ('lu', 'refresh-cw'),
    'imageaws': ('lu', 'image'), 'protochain': ('lu', 'link'), 'anyposter': ('lu', 'file-image'),
    'aifoundations': ('lu', 'sparkles'), 'repos': ('lu', 'folder-git-2'),
}

def mark(kind, name, x, y, size):
    path = {'si': SI, 'lu': LU, 'sh': SH}[kind] + f'/{name}.svg'
    s = open(path).read()
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S).strip()
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    inner = s[s.index('>') + 1:s.rindex('</svg>')]
    inner = re.sub(r'<title>.*?</title>', '', inner)
    if kind == 'lu':
        attrs = 'fill="none" stroke="#fafafa" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    else:
        attrs = 'fill="#fafafa"'
        inner = inner.replace('currentColor', '#fafafa')
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{vb}" {attrs}>{inner}</svg>'

T = 112  # tile size, as on shadcn.io (size-28)
def tile(kind, name):
    m = 50
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {T} {T}" width="{T}" height="{T}">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141414"/><stop offset="1" stop-color="#0b0b0b"/></linearGradient></defs>
<rect x=".5" y=".5" width="{T-1}" height="{T-1}" rx="28" fill="url(#g)" stroke="#ffffff" stroke-opacity=".12"/>
<rect x="6.5" y="6.5" width="{T-13}" height="{T-13}" rx="22" fill="none" stroke="#ffffff" stroke-opacity=".06"/>
<path d="M28 1.5h56" stroke="#ffffff" stroke-opacity=".14"/>
{mark(kind, name, (T-m)/2, (T-m)/2, m)}
</svg>'''

for out, (kind, name) in ICONS.items():
    open(f'{OUT}/{out}.svg', 'w').write(tile(kind, name))
print(len(ICONS), 'tiles')
