# Sinh cover_demo.tex: bìa demo A4 cho Lab Manual / Solutions / Installation Guide (CO2037)
# Ý tưởng: băng xanh vát cạnh sắc như bìa Bộ nhận diện HCMUT + motif lưới tam giác lục giác
# + chip và mạch in nối tới các linh kiện bán dẫn.
# Chạy:  python3 gen_cover.py  rồi  xelatex cover_demo.tex  (2 lượt)
import math, random
S3 = math.sqrt(3)

# ---------------------------------------------------------------- lưới tam giác lục giác
def hex_mesh(cx, cy, n, a, fade_dir=(-1, -0.6), seed=7):
    rnd = random.Random(seed)
    pal = [('bknavy', 6), ('bkblue', 9), ('bkmid', 8), ('bksky', 8), ('bkpale', 7), ('bkice', 6),
           ('bkslate', 3), ('bkamber', 1)]
    names = [p for p, w in pal for _ in range(w)]
    R = n * a; out = []
    fx, fy = fade_dir; fl = math.hypot(fx, fy); fx, fy = fx / fl, fy / fl
    for j in range(-n, n + 1):
        for i in range(-2 * n, 2 * n + 1):
            p = lambda ii, jj: (cx + ii * a + jj * a / 2, cy + jj * a * S3 / 2)
            for tri in ((p(i, j), p(i + 1, j), p(i, j + 1)), (p(i + 1, j), p(i, j + 1), p(i + 1, j + 1))):
                gx = sum(t[0] for t in tri) / 3 - cx; gy = sum(t[1] for t in tri) / 3 - cy
                if abs(gy) <= R * S3 / 2 - 1e-6 and S3 * abs(gx) + abs(gy) <= S3 * R - 1e-6:
                    d = (gx * fx + gy * fy) / R
                    op = max(0.10, min(0.95, 0.62 - 0.45 * d + rnd.uniform(-0.18, 0.18)))
                    if rnd.random() < 0.16: continue
                    pts = ' -- '.join(f'({x:.3f},{y:.3f})' for x, y in tri)
                    out.append(f'\\fill[{rnd.choice(names)},opacity={op:.2f}] {pts} -- cycle;')
    hexp = ' -- '.join(f'({cx+R*math.cos(math.radians(k*60)):.3f},{cy+R*math.sin(math.radians(k*60)):.3f})' for k in range(6))
    out.append(f'\\begin{{scope}}\\clip {hexp} -- cycle;')
    for k in range(-2 * n, 2 * n + 1):
        y = cy + k * a * S3 / 2
        out.append(f'\\draw[white,line width=0.5pt] ({cx-R-1:.3f},{y:.3f}) -- ({cx+R+1:.3f},{y:.3f});')
    L = 2.2 * R
    for k in range(-4 * n, 4 * n + 1):
        x0 = cx + k * a
        out.append(f'\\draw[white,line width=0.5pt] ({x0-L/2:.3f},{cy-L*S3/2:.3f}) -- ({x0+L/2:.3f},{cy+L*S3/2:.3f});')
        out.append(f'\\draw[white,line width=0.5pt] ({x0+L/2:.3f},{cy-L*S3/2:.3f}) -- ({x0-L/2:.3f},{cy+L*S3/2:.3f});')
    out.append('\\end{scope}')
    return '\n'.join(out)

CX, CY, N, A = 15.2, 17.6, 5, 1.16      # lục giác: tâm, số tam giác/cạnh, cạnh tam giác
MESH = hex_mesh(CX, CY, N, A)

# ---------------------------------------------------------------- mạch (đường in + linh kiện)
# Mọi đường in vẽ 2 lớp: lớp "halo" trắng cho TẤT CẢ đường trước, rồi mới tới lớp màu,
# nên không đường nào bị đường khác cắt trắng. Via (nút tròn) đều nằm ngoài lục giác.
TRACES = [  # (danh sách điểm, màu) -- toạ độ cm; chân chip: trái x=13.5, phải x=16.9, trên y=19.3, dưới y=15.9
    # trái: R (tải collector), D (vào base), C (tụ thoát emitter), một đường ra via
    ([(13.5, 18.5), (11.9, 18.5), (10.8, 19.6), (9.4, 19.6)], 'bknavy'),
    ([(13.5, 17.9), (11.0, 17.9), (10.4, 17.3), (9.4, 17.3)], 'bknavy'),
    ([(13.5, 17.3), (12.2, 17.3), (11.2, 16.3), (9.4, 16.3)], 'bknavy'),
    ([(13.5, 16.7), (12.8, 16.7), (11.8, 15.7), (9.6, 15.7), (8.4, 14.5), (6.4, 14.5)], 'bknavy'),
    # trên: bó dây song song rẽ chéo, via đặt xa phía trên
    ([(14.3, 19.3), (14.3, 21.4), (12.0, 23.7), (11.2, 23.7)], 'bknavy'),
    ([(14.9, 19.3), (14.9, 21.8), (12.75, 23.95)], 'bknavy'),
    ([(15.5, 19.3), (15.5, 24.1)], 'bknavy'),
    ([(16.1, 19.3), (16.1, 21.2), (18.6, 23.7), (19.4, 23.7)], 'bknavy'),
    # phải: hai dây vòng quanh khối lục giác bên phải, cặp giữa chạy song song ra mép giấy
    ([(16.9, 18.5), (18.1, 18.5), (18.9, 19.3), (20.3, 19.3), (20.9, 18.7), (21.3, 18.7)], 'bknavy'),
    ([(16.9, 17.9), (21.3, 17.9)], 'bknavy'),
    ([(16.9, 17.3), (21.3, 17.3)], 'bknavy'),
    ([(16.9, 16.7), (18.1, 16.7), (18.9, 15.9), (20.3, 15.9), (20.9, 16.5), (21.3, 16.5)], 'bknavy'),
    # dưới: hai ngõ vào op-amp, một via, một đường quét dài sang phải
    ([(14.3, 15.9), (14.3, 12.6), (13.6, 11.9), (13.6, 9.9), (15.4, 9.9)], 'bknavy'),
    ([(14.9, 15.9), (14.9, 10.9), (15.4, 10.9)], 'bknavy'),
    ([(15.5, 15.9), (15.5, 13.2), (17.0, 11.7), (17.75, 11.7)], 'bknavy'),
    ([(16.1, 15.9), (16.1, 14.6), (17.6, 13.1), (19.6, 13.1), (20.4, 12.3)], 'bknavy'),
    # op-amp -> cổng MOSFET
    ([(17.4, 10.4), (17.9, 10.4), (17.9, 8.9), (18.5, 8.9)], 'bknavy'),
]
VIAS = [(11.2, 23.7), (12.75, 23.95), (15.5, 24.1), (19.4, 23.7), (6.4, 14.5), (17.75, 11.7), (20.4, 12.3)]

def path(pts): return ' -- '.join(f'({x},{y})' for x, y in pts)
halo = '\n'.join(f'\\draw[white,line width=4.6pt,line join=miter,line cap=rect] {path(p)};' for p, c in TRACES)
lines = '\n'.join(f'\\draw[{c},line width=1.6pt,line join=miter,line cap=rect] {path(p)};' for p, c in TRACES)
vias = '\n'.join(f'\\via{{({x},{y})}}' for x, y in VIAS)

PARTS = r'''
% ---- nhánh trái: R -> collector, D -> base, C -> emitter (BJT lật ngang, base quay phải)
\node[npn, xscale=-1, color=bknavy, line width=1.6pt, scale=1.3, anchor=B] (Q) at (5.8,17.3) {};
\draw[bknavy,line width=1.6pt] (9.4,19.6) to[R, color=bknavy] (7.6,19.6) -| (Q.C);
\draw[bknavy,line width=1.6pt] (9.4,17.3) to[D*, color=bkblue] (7.6,17.3) -- (Q.B);
\draw[bknavy,line width=1.6pt] (9.4,16.3) to[C, color=bknavy] (7.6,16.3) -- (Q.E |- 0,16.3);
\draw[bknavy,line width=1.6pt] (Q.E) -- (Q.E |- 0,15.45) node[ground, color=bknavy, line width=1.6pt, scale=1.25]{};
% nguồn cấp collector lên via
\draw[white,line width=4.6pt] (Q.C |- 0,19.6) -- ++(0,0.9) -- ++(-0.8,0.8);
\draw[bknavy,line width=1.6pt,line join=miter] (Q.C |- 0,19.6) -- ++(0,0.9) -- ++(-0.8,0.8) coordinate (vcc);
\via{(vcc)}
% ---- op-amp (tam giác sắc, dấu + - cùng màu viền, nét đậm)
\fill[white] (15.4,9.4) -- (15.4,11.4) -- (17.4,10.4) -- cycle;
\draw[bknavy,line width=1.8pt,line join=miter] (15.4,9.4) -- (15.4,11.4) -- (17.4,10.4) -- cycle;
\draw[bknavy,line width=1.8pt] (15.63,10.9) -- (15.97,10.9);
\draw[bknavy,line width=1.8pt] (15.63,9.9) -- (15.97,9.9) (15.8,9.73) -- (15.8,10.07);
% ---- MOSFET: tải R ở drain lên via, source xuống đất
\node[nmos, color=bkblue, line width=1.6pt, scale=1.3, anchor=G] (M) at (18.5,8.9) {};
\draw[bknavy,line width=1.6pt] (M.D) to[R, color=bknavy] ++(0,1.6) -- ++(0,0.35) coordinate (vdd);
\via{(vdd)}
\draw[bknavy,line width=1.6pt] (M.S) -- ++(0,-0.4) node[ground, color=bknavy, line width=1.6pt, scale=1.25]{};
'''

# ---------------------------------------------------------------- chip (vuông, sắc cạnh)
pins = []
for k in (-0.9, -0.3, 0.3, 0.9):   # 4 chân mỗi cạnh, kiểu biểu tượng vi mạch
    pins += [f'\\fill[bkblue] (13.5,{CY+k-0.11:.2f}) rectangle (13.9,{CY+k+0.11:.2f});',
             f'\\fill[bkblue] (16.5,{CY+k-0.11:.2f}) rectangle (16.9,{CY+k+0.11:.2f});',
             f'\\fill[bkblue] ({CX+k-0.11:.2f},18.9) rectangle ({CX+k+0.11:.2f},19.3);',
             f'\\fill[bkblue] ({CX+k-0.11:.2f},15.9) rectangle ({CX+k+0.11:.2f},16.3);']
CHIP = rf'''
\fill[white,rounded corners=7pt] ({CX-1.52},{CY-1.52}) rectangle ({CX+1.52},{CY+1.52});
''' + '\n'.join(pins) + rf'''
\fill[bkblue,rounded corners=6pt] ({CX-1.38},{CY-1.38}) rectangle ({CX+1.38},{CY+1.38});
\fill[bknavy,rounded corners=3pt] ({CX-1.08},{CY-1.08}) rectangle ({CX+1.08},{CY+1.08});
\fill[bksky,rounded corners=1.5pt] ({CX-0.92},{CY+0.48}) rectangle ({CX-0.48},{CY+0.92});   % ô đánh dấu chân 1
\node at ({CX+0.05},{CY-0.18}) {{\includegraphics[width=1.62cm]{{hcmut_text_white.png}}}};'''

# ---------------------------------------------------------------- băng trên/dưới vát sắc
m1 = (26.6 - 25.2) / 21.1          # độ dốc mép dưới băng đầu
def yh(x, off=0.0): return 25.2 + m1 * (x + 0.05) + off
m2 = (2.5 - 1.0) / 21.1            # độ dốc mép trên băng chân
def yf(x, off=0.0): return 1.0 + m2 * (x + 0.05) + off
def band(x0, x1, f, off_lo, off_hi, col):
    return (f'\\fill[{col}] ({x0},{f(x0,off_lo):.3f}) -- ({x1},{f(x1,off_lo):.3f}) -- '
            f'({x1},{f(x1,off_hi):.3f}) -- ({x0},{f(x0,off_hi):.3f}) -- cycle;')

HEADER = '\n'.join([
    f'\\fill[bknavy] (-0.05,29.75) -- (21.05,29.75) -- (21.05,{yh(21.05):.3f}) -- (-0.05,{yh(-0.05):.3f}) -- cycle;',
    r'\fill[bkblue] (17.4,29.75) -- (21.05,29.75) -- (21.05,27.75) -- cycle;',
    band(-0.05, 11.6, yh, -0.80, -0.36, 'bkblue'),
    band(13.8, 21.05, yh, -0.62, -0.36, 'bknavy'),
])
FOOTER = '\n'.join([
    f'\\fill[bknavy] (-0.05,-0.05) -- (21.05,-0.05) -- (21.05,{yf(21.05):.3f}) -- (-0.05,{yf(-0.05):.3f}) -- cycle;',
    r'\fill[bkblue] (-0.05,-0.05) -- (6.2,-0.05) -- (-0.05,0.75) -- cycle;',
    band(6.4, 21.05, yf, 0.36, 0.80, 'bkblue'),
    band(-0.05, 4.4, yf, 0.36, 0.62, 'bknavy'),
])

# ---------------------------------------------------------------- 3 biến thể
VARIANTS = [
    dict(kind='LABORATORY', kind2='MANUAL', sub='LTspice Simulation Labs', note=None, tag=None),
    dict(kind='SOLUTIONS', kind2='MANUAL', sub='LTspice Simulation Labs', note=None, tag='FOR INSTRUCTORS ONLY'),
    dict(kind='INSTALLATION', kind2='GUIDE', sub='LTspice Offline Installation', note=None, tag=None),
]

def page(v):
    size = 44 if len(v['kind']) <= 10 else 38
    extra = ''
    if v['note']:
        extra += rf'\node[anchor=west,bkslate!90!black,font=\arial\fontsize{{11}}{{13}}\selectfont] at (1.8,6.25) {{{v["note"]}}};'
    if v['tag']:
        extra += (r'\node[anchor=west,fill=bkamber,text=bknavy,inner xsep=7pt,inner ysep=4pt,'
                  r'font=\arialb\fontsize{9.5}{10}\selectfont\addfontfeature{LetterSpace=6}] at (1.8,6.15) {' + v['tag'] + '};')
    return rf'''
\begin{{tikzpicture}}[remember picture,overlay,shift={{(current page.south west)}}]
{MESH}
{halo}
{lines}
{PARTS}
{vias}
{CHIP}
% ---------- băng đầu ----------
{HEADER}
\node at (2.45,27.6) {{\includegraphics[height=3.05cm]{{hcmut_white_border.png}}}};
\node[anchor=west,white,font=\arialb\fontsize{{10}}{{12}}\selectfont] at (4.45,28.4) {{VIETNAM NATIONAL UNIVERSITY – HO CHI MINH CITY}};
\node[anchor=west,white,font=\arialb\fontsize{{13.5}}{{15}}\selectfont] at (4.45,27.65) {{HO CHI MINH CITY UNIVERSITY OF TECHNOLOGY}};
\node[anchor=west,bkfac,font=\arialb\fontsize{{10.5}}{{12}}\selectfont\addfontfeature{{LetterSpace=3}}] at (4.45,26.85) {{FACULTY OF COMPUTER SCIENCE AND ENGINEERING}};
% ---------- khối tiêu đề ----------
\node[anchor=west,bkblue,font=\arialb\fontsize{{11}}{{12}}\selectfont\addfontfeature{{LetterSpace=10}}] at (1.8,11.95) {{ELECTRONIC DEVICES AND CIRCUITS - CO2037}};
\fill[bknavy] (1.85,11.05) rectangle (3.25,11.2);
\fill[bkblue] (3.4,11.05) -- (3.75,11.05) -- (3.9,11.2) -- (3.55,11.2) -- cycle;
\fill[bksky] (4.0,11.05) -- (4.2,11.05) -- (4.35,11.2) -- (4.15,11.2) -- cycle;
\node[anchor=west,bknavy,font=\advb\fontsize{{{size}}}{{{size}}}\selectfont] at (1.65,9.95) {{{v['kind']}}};
\node[anchor=west,bknavy,font=\advb\fontsize{{{size}}}{{{size}}}\selectfont] at (1.65,8.35) {{{v['kind2']}}};
\node[anchor=west,bkblue,font=\adv\fontsize{{21}}{{24}}\selectfont] at (1.75,7.0) {{{v['sub']}}};
{extra}
% ---------- giảng viên ----------
\fill[bkblue] (1.85,3.3) rectangle (1.97,4.55);
\node[anchor=west,bkslate!90!black,font=\arialb\fontsize{{8.5}}{{10}}\selectfont\addfontfeature{{LetterSpace=12}}] at (2.2,4.25) {{LECTURER}};
\node[anchor=west,bknavy,font=\advb\fontsize{{16}}{{18}}\selectfont] at (2.15,3.6) {{Dr. Lê Trọng Nhân}};
% ---------- băng chân ----------
{FOOTER}
\node[white,font=\arialb\fontsize{{10.5}}{{12}}\selectfont\addfontfeature{{LetterSpace=6}}] at (10.5,0.85) {{HO CHI MINH CITY, DECEMBER 2026}};
\end{{tikzpicture}}
\null\clearpage'''

doc = r'''% Bìa demo CO2037 -- sinh bởi gen_cover.py (không sửa tay; sửa trong script rồi chạy lại)
\documentclass[a4paper]{article}
\usepackage[margin=0pt]{geometry}
\usepackage{fontspec}
\usepackage[RPvoltages]{circuitikz}
\usetikzlibrary{calc}
\usepackage{graphicx}
\pagestyle{empty}
\newfontfamily\adv[Extension=.otf,UprightFont=texgyreadventor-regular,BoldFont=texgyreadventor-bold]{texgyreadventor}
\newfontfamily\advb[Extension=.otf,UprightFont=texgyreadventor-bold]{texgyreadventorb}
\IfFontExistsTF{Arial}{\newfontfamily\arial{Arial}\newfontfamily\arialb{Arial Bold}}
  {\newfontfamily\arial{Liberation Sans}\newfontfamily\arialb{Liberation Sans Bold}}
% Màu theo Bộ nhận diện HCMUT: xanh đậm RGB(3,43,145), xanh sáng #1488DB + các sắc độ
\definecolor{bknavy}{RGB}{3,43,145}
\definecolor{bkblue}{HTML}{1488DB}
\definecolor{bkmid}{HTML}{4FA3E3}
\definecolor{bksky}{HTML}{8CC4EE}
\definecolor{bkpale}{HTML}{BFDDF5}
\definecolor{bkice}{HTML}{DDEDF9}
\definecolor{bkslate}{HTML}{7F8FA6}
\definecolor{bkamber}{HTML}{F5B335}
\definecolor{bkfac}{HTML}{7CC8FA}   % dòng Khoa trên nền xanh đậm
\ctikzset{bipoles/length=1.3cm}
% Via (lỗ xuyên mạch in): vòng xanh, lõi trắng
\newcommand{\via}[1]{\fill[white] #1 circle (0.24); \fill[bkblue] #1 circle (0.18); \fill[white] #1 circle (0.075);}
\begin{document}
''' + '\n'.join(page(v) for v in VARIANTS) + '\n\\end{document}\n'
open('cover_demo.tex', 'w', encoding='utf-8').write(doc)
print('written', len(doc))


# ======================================================================================
# Bản dùng chung cho tài liệu: ../Report/shared/cover_en.tex
# Mỗi file gốc (manual/solutions/install_guide) định nghĩa trước khi \input{shared/cover}:
#   \coverLineA, \coverLineB (2 dòng tiêu đề lớn), \coverSubEN (tiêu đề phụ),
#   \coverTag (nhãn vàng, để trống nếu không có), \coverTitleSize (cỡ chữ tiêu đề, pt)
# ======================================================================================
def page_tpl():
    p = page(dict(kind='@@A@@', kind2='@@B@@', sub='@@SUB@@', note=None, tag='@@TAG@@'))
    p = p.replace('@@A@@', r'\coverLineA').replace('@@B@@', r'\coverLineB').replace('@@SUB@@', r'\coverSubEN')
    tagnode = p[p.index(r'\node[anchor=west,fill=bkamber'):]
    tagnode = tagnode[:tagnode.index('@@TAG@@};') + len('@@TAG@@};')]
    p = p.replace(tagnode, r'\ifx\coverTag\empty\else ' + tagnode.replace('@@TAG@@', r'\coverTag') + r'\fi')
    p = p.replace(r'\fontsize{44}{44}', r'\fontsize{\coverTitleSize}{\coverTitleSize}').replace(r'\fontsize{38}{38}', r'\fontsize{\coverTitleSize}{\coverTitleSize}')
    p = p.replace('{hcmut_white_border.png}', '{images/common/hcmut_white_border.png}').replace('{hcmut_text_white.png}', '{images/common/hcmut_text_white.png}')
    p = p.replace(r'\begin{tikzpicture}[remember picture,overlay,shift={(current page.south west)}]',
                  r'\begin{tikzpicture}[remember picture,overlay,shift={(current page.south west)}]' + '\n' + r'\ctikzset{bipoles/length=1.3cm}')
    p = p.replace(r'\null\clearpage', '')
    return p

shared = r"""% =====================================================================
%  BÌA TIẾNG ANH (manual, solutions, install guide) -- SINH TỰ ĐỘNG bởi CoverDemo/gen_cover.py
%  Không sửa tay: sửa trong gen_cover.py rồi chạy lại.  Cần XeLaTeX, circuitikz, 2 lượt biên dịch.
% =====================================================================
\newfontfamily\adv[Extension=.otf,UprightFont=texgyreadventor-regular,BoldFont=texgyreadventor-bold]{texgyreadventor}
\newfontfamily\advb[Extension=.otf,UprightFont=texgyreadventor-bold]{texgyreadventorb}
\IfFontExistsTF{Arial}{\newfontfamily\arial{Arial}\newfontfamily\arialb{Arial Bold}}
  {\newfontfamily\arial{Liberation Sans}\newfontfamily\arialb{Liberation Sans Bold}}
\definecolor{bknavy}{RGB}{3,43,145}
\definecolor{bkblue}{HTML}{1488DB}
\definecolor{bkmid}{HTML}{4FA3E3}
\definecolor{bksky}{HTML}{8CC4EE}
\definecolor{bkpale}{HTML}{BFDDF5}
\definecolor{bkice}{HTML}{DDEDF9}
\definecolor{bkslate}{HTML}{7F8FA6}
\definecolor{bkamber}{HTML}{F5B335}
\definecolor{bkfac}{HTML}{7CC8FA}
\providecommand{\via}[1]{\fill[white] #1 circle (0.24); \fill[bkblue] #1 circle (0.18); \fill[white] #1 circle (0.075);}
\begin{titlepage}
\thispagestyle{empty}
""" + page_tpl() + r"""
\null
\end{titlepage}
"""
open('../Report/shared/cover_en.tex', 'w', encoding='utf-8').write(shared)
print('shared cover written', len(shared))
