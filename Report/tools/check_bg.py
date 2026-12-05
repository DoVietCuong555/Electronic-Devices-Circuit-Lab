"""Kiem tra mau nen anh chup LTspice trong Report/labs/lab*/images.
Chay tu thu muc Report:  python tools/check_bg.py
In ra cac anh co nen khong phai trang (#FFFFFF). Anh hop thoai Windows (#F0F0F0) duoc bo qua."""
import glob
from collections import Counter
from PIL import Image
bad = 0
for f in sorted(glob.glob('labs/lab*/images/*/*.png')):
    im = Image.open(f).convert('RGB'); w, h = im.size; px = im.load()
    pts = [(x, y) for x in range(0, w, max(1, w // 40)) for y in range(0, h, max(1, h // 40))]
    col, _ = Counter(px[p] for p in pts).most_common(1)[0]
    if min(col) >= 250 or col in ((240, 240, 240), (249, 249, 249)):
        continue
    bad += 1
    print(f"{f}\t#{col[0]:02X}{col[1]:02X}{col[2]:02X}")
print(f"-- {bad} anh chua dat nen trang")
