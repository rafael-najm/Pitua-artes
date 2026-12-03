"""Compõe trilhas instrumentais simples e originais (sem direitos autorais) para os Reels.

Piano suave (síntese aditiva com decaimento), baixo e um pad, com reverb por convolução.
Uso: python trilha.py calma|alegre saida.wav [segundos]
"""
import sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import fftconvolve

SR = 44100
rng = np.random.default_rng(7)


def hz(nota):
    return 440.0 * 2 ** ((nota - 69) / 12)


def piano(f, dur, vel=0.5, brilho=1.0):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * (2.2 + f / 900)) * (1 - np.exp(-t * 300))
    s = np.zeros_like(t)
    for k, a in enumerate([1, 0.45 * brilho, 0.22 * brilho, 0.12 * brilho, 0.06 * brilho], 1):
        s += a * np.sin(2 * np.pi * f * k * (1 + 0.0004 * k * k) * t) * np.exp(-t * k * 0.6)
    return vel * s * env


def marimba(f, dur, vel=0.5):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 7) * (1 - np.exp(-t * 500))
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 25)
    return vel * s * env


def pad(fs, dur, vel=0.08):
    t = np.arange(int(SR * dur)) / SR
    env = np.minimum(1, t / 0.8) * np.minimum(1, (dur - t) / 0.8)
    s = sum(np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) + 0.3 * np.sin(2 * np.pi * f * 2.003 * t) for f in fs)
    return vel * s * env / len(fs)


def reverb(x, seg=2.2, mix=0.28):
    n = int(SR * seg)
    ir = rng.normal(0, 1, n) * np.exp(-np.arange(n) / SR * 3.2)
    ir[0] = 0
    w = fftconvolve(x, ir)[: len(x)]
    w /= np.abs(w).max() + 1e-9
    return x * (1 - mix) + w * mix * np.abs(x).max()


def compoe(estilo, total):
    if estilo == 'calma':   # bossa lenta em Ré maior: Dmaj7 Bm7 Em7 A7
        bpm, voz = 78, piano
        acordes = [[62, 66, 69, 73], [59, 62, 66, 69], [64, 67, 71, 74], [57, 61, 64, 67]]
        baixos = [38, 35, 40, 33]
        padrao = [0, 2, 1, 3, 2, 1, 3, 2]  # arpejo em colcheias
    else:                   # alegre em Fá maior: F C Dm Bb
        bpm, voz = 112, marimba
        acordes = [[65, 69, 72, 77], [60, 64, 67, 72], [62, 65, 69, 74], [58, 62, 65, 70]]
        baixos = [41, 36, 38, 34]
        padrao = [0, 1, 2, 3, 2, 1, 2, 3]
    beat = 60 / bpm
    compasso = 4 * beat
    n = int(SR * (total + 3))
    mix = np.zeros(n)

    def soma(sig, t0):
        i = int(t0 * SR)
        j = min(n, i + len(sig))
        mix[i:j] += sig[: j - i]

    t, c = 0.0, 0
    while t < total:
        ac, bx = acordes[c % 4], baixos[c % 4]
        soma(pad([hz(m) for m in ac[:3]], compasso + 0.6), t)
        soma(piano(hz(bx), compasso, 0.32, 0.4), t)
        if estilo == 'calma':
            soma(piano(hz(bx + 7), beat * 2, 0.18, 0.4), t + beat * 2.5)  # balanço de bossa
        for k, idx in enumerate(padrao):
            nota = ac[idx] + (12 if (c // 4) % 2 and k % 4 == 3 else 0)
            v = 0.22 + 0.06 * (k % 2 == 0) + rng.uniform(-0.03, 0.03)
            atraso = rng.uniform(0, 0.012)
            soma(voz(hz(nota), beat * 1.6, v), t + k * beat / 2 + atraso)
        if estilo == 'alegre' and c % 2 == 1:  # melodia simples nos compassos pares
            mel = [ac[3] + 12, ac[2] + 12, ac[3] + 12, ac[1] + 12]
            for k, m in enumerate(mel):
                soma(marimba(hz(m), beat, 0.16), t + k * beat)
        t += compasso
        c += 1
    mix = mix[: int(SR * total)]
    mix = reverb(mix)
    fade = int(SR * 2.5)
    mix[-fade:] *= np.linspace(1, 0, fade)
    mix[: int(SR * 0.3)] *= np.linspace(0, 1, int(SR * 0.3))
    mix /= np.abs(mix).max() / 0.85
    return np.stack([mix, np.roll(mix, 220) * 0.97], 1)


if __name__ == '__main__':
    estilo, saida = sys.argv[1], sys.argv[2]
    total = float(sys.argv[3]) if len(sys.argv) > 3 else 45
    wavfile.write(saida, SR, (compoe(estilo, total) * 32767).astype(np.int16))
