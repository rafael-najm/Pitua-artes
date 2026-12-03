"""Animação dos quadros de "Ritmos em papel": os 6 quadros vão chegando, um a um, sobre uma mesa de madeira.

Uso: python ritmos.py pasta_com_arte1..6.png saida.mp4
"""
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H, FPS = 1080, 1920, 30
DUR = 5.0
LADO = 320


def mesa(seed=3):
    """Tampo de madeira clara em tábuas verticais, com veios finos ao longo da tábua."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    LT = 270
    tabua = (x // LT).astype(int)

    def ruido(esc, amp):
        r = rng.normal(0, 1, (H // esc + 2, W // esc + 2)).astype(np.float32)
        return amp * np.array(Image.fromarray(r).resize((W, H), Image.BICUBIC))

    curva = ruido(400, 10) + ruido(120, 2.5)          # o veio ondula de leve ao longo da tábua
    xx = x + curva + rng.uniform(0, 300, 8)[tabua]
    veio = 0.0
    for freq, amp in ((0.21, 0.45), (0.083, 0.35), (0.037, 0.2)):
        veio = veio + amp * (np.sin(xx * freq + ruido(300, 1.2)) * 0.5 + 0.5)
    veio = veio ** 2.2
    fibra = ruido(4, 1.0) * 0.6 + np.repeat(rng.normal(0, 1, (1, W)).astype(np.float32), H, 0) * 2.0
    base = np.array([226, 198, 160], np.float32)
    escuro = np.array([204, 168, 124], np.float32)
    tom = rng.uniform(-7, 7, 8)[tabua][..., None]
    img = base + (escuro - base) * veio[..., None] + tom + fibra[..., None]
    junta = (x % LT) < 3
    img[junta] *= 0.84
    luz = 1.04 - 0.10 * ((x - W / 2) ** 2 + (y - H * 0.45) ** 2) / (W * W)
    img *= luz[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


def carta(path):
    im = Image.open(path).convert('RGB')
    s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
    return im.resize((LADO, LADO), Image.LANCZOS)


def sombra(lado, raio=18):
    m = Image.new('L', (lado + 4 * raio, lado + 4 * raio), 0)
    ImageDraw.Draw(m).rectangle((2 * raio, 2 * raio, 2 * raio + lado, 2 * raio + lado), fill=120)
    return m.filter(ImageFilter.GaussianBlur(raio))


def ease_back(t):
    c1, c3 = 1.4, 2.4
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2


def main():
    pasta, saida = sys.argv[1], sys.argv[2]
    fundo = mesa()
    cartas = [carta(f'{pasta}/arte{i}.png') for i in (1, 2, 3, 4, 5, 6)]
    gx = [W / 2 - LADO - 22, W / 2, W / 2 + LADO + 22]
    gy = [830, 1185]  # 3 x 2, deixando o alto e a base livres para os textos
    alvo = [(gx[i % 3], gy[i // 3]) for i in range(6)]
    giro_final = [-3, 2.5, 2, -2.5, -1.5, 3]
    vindo = [(-700, -300), (W + 700, -200), (-700, 0), (W + 700, 100), (-700, 300), (W + 700, 400)]
    inicio = [0.15 + 0.42 * i for i in range(6)]
    voo = 0.55
    sh = sombra(LADO)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'fast',
                          '-pix_fmt', 'yuv420p', saida], stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)):
        t = f / FPS
        quadro = fundo.copy()
        for i, c in enumerate(cartas):
            u = (t - inicio[i]) / voo
            if u <= 0:
                continue
            u = min(1.0, u)
            e = ease_back(u)
            (ax, ay), (vx, vy) = alvo[i], vindo[i]
            cx = vx + (ax - vx) * e
            cy = vy + (ay - vy) * e if vy < 0 else ay + (1 - e) * (vy - 0) * 0.0 + (1 - e) * -200
            if vx < 0 or vx > W:
                cy = ay + (1 - e) * (vy * 0.3)
            ang = giro_final[i] + (1 - e) * (25 if vx < 0 else -25)
            esc = 1 + 0.15 * (1 - min(1, u * 1.2))
            lado = int(LADO * esc)
            cc = c.resize((lado, lado), Image.LANCZOS).rotate(ang, Image.BICUBIC, expand=True, fillcolor=(0, 0, 0))
            mask = Image.new('L', (lado, lado), 255).rotate(ang, Image.BICUBIC, expand=True)
            ss = sh.resize((lado + 72, lado + 72)).rotate(ang, Image.BICUBIC, expand=True)
            alt = 14 + 40 * (1 - min(1, u * 1.3))
            quadro.paste((40, 25, 10), (int(cx - ss.width / 2 + alt * 0.4), int(cy - ss.height / 2 + alt)), ss)
            quadro.paste(cc, (int(cx - cc.width / 2), int(cy - cc.height / 2)), mask)
        # zoom bem lento no conjunto, para a tela não ficar parada
        z = 1 + 0.035 * t / DUR
        if z > 1.0001:
            zw, zh = int(W / z), int(H / z)
            quadro = quadro.crop(((W - zw) // 2, (H - zh) // 2, (W - zw) // 2 + zw, (H - zh) // 2 + zh)).resize((W, H), Image.LANCZOS)
        p.stdin.write(quadro.tobytes())
    p.stdin.close()
    p.wait()


if __name__ == '__main__':
    main()
