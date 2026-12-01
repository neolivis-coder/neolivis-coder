"""Gibberish cartoon 'voices' (original, synthesized) for toon videos, mixed over a music wav.
Usage: python3 toon_voice.py lines.json music.wav out.wav
lines.json: {"dur": s, "lines": [[start, end, who, ...], ...]}; who 'L' = high voice, 'P' = low grumpy voice."""
import json, sys, wave, numpy as np
SR = 44100
meta = json.load(open(sys.argv[1]))
w = wave.open(sys.argv[2]); n = w.getnframes(); music = np.frombuffer(w.readframes(n), dtype=np.int16).reshape(-1, 2).astype(float) / 32768; w.close()
N = int(SR * meta['dur']); out = np.zeros((N, 2))
out[:min(N, len(music))] += 0.45 * music[:N]
rng = np.random.default_rng(3)
VOICE = {'L': (520, 0.075), 'P': (190, 0.11)}  # base Hz, syllable length
for st, en, who, *_ in meta['lines']:
    base, syl = VOICE[who]
    t0 = st + 0.05
    while t0 < en - 0.15:
        L = int(SR * syl); t = np.arange(L) / SR
        f = base * 2 ** (rng.integers(-4, 6) / 12)
        glide = f * (1 + 0.15 * np.sin(2 * np.pi * 6 * t))
        ph = 2 * np.pi * np.cumsum(glide) / SR
        tone = np.sin(ph) + 0.35 * np.sign(np.sin(ph)) * (0.6 if who == 'P' else 0.3) + 0.2 * np.sin(2 * ph)
        env = np.minimum(1, t / 0.008) * np.exp(-t / (syl * 0.7))
        s0 = int(t0 * SR)
        if s0 + L < N:
            out[s0:s0 + L] += (0.22 * tone * env)[:, None]
        t0 += syl * (1.15 + 0.5 * rng.random())
out = np.clip(out, -1, 1)
wo = wave.open(sys.argv[3], 'wb'); wo.setnchannels(2); wo.setsampwidth(2); wo.setframerate(SR)
wo.writeframes((out * 32767).astype(np.int16).tobytes()); wo.close()
