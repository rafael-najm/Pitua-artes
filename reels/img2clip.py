"""Foto -> clipe vertical 1080x1920 com zoom lento (para entrar nos Reels como os vídeos).
uso: img2clip.py foto.png saida.mp4 dur [fundo_hex] [largura] [crop x0,y0,x1,y1]"""
import subprocess, sys
from PIL import Image
src, out, dur = sys.argv[1], sys.argv[2], float(sys.argv[3])
fundo = sys.argv[4] if len(sys.argv) > 4 else 'ffffff'
larg = int(sys.argv[5]) if len(sys.argv) > 5 else 1000
im = Image.open(src).convert('RGB')
if len(sys.argv) > 6:
    im = im.crop(tuple(int(v) for v in sys.argv[6].split(',')))
W, H = 2160, 3840  # trabalha em 2x para o zoom não tremer
from PIL import ImageFilter, ImageEnhance
if fundo in ('blur', 'cover'):
    k = max(W / im.width, H / im.height)
    big = im.resize((int(im.width * k) + 1, int(im.height * k) + 1), Image.LANCZOS)
    bx, by = (big.width - W) // 2, (big.height - H) // 2
    cv = big.crop((bx, by, bx + W, by + H))
    if fundo == 'blur':
        cv = ImageEnhance.Brightness(cv.filter(ImageFilter.GaussianBlur(60))).enhance(0.92)
else:
    cv = Image.new('RGB', (W, H), '#' + fundo)
w = larg * 2; h = int(im.height * w / im.width)
if h > H:
    h = H; w = int(im.width * h / im.height)
if fundo != 'cover':
    cv.paste(im.resize((w, h), Image.LANCZOS), ((W - w) // 2, (H - h) // 2))
tmp = out + '.png'; cv.save(tmp)
n = int(dur * 30)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', tmp, '-vf',
                f"zoompan=z='1+0.07*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30,format=yuv420p",
                '-frames:v', str(n), '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', out], check=True)
