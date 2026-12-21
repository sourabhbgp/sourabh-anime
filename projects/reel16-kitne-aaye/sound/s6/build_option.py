"""Scene 4 option: a COPY of s4-r4.wav with Mummy's question as "Paper ka result aaya, beta?". Run from sound/s6: bash run.sh build_option.py [take number] [out]
Same chain as build_s4_r3.py (gain, pan, room). One needle click (r4 8.753) would fall on "beta?": left out. All other samples are s4-r4.wav."""
import sys; sys.path.insert(0, "../s3")
from lib345 import *
from cutlist import C
k = sys.argv[1]; out = sys.argv[2]; os.chdir(f"{HERE}/../s4"); assert not os.path.exists(out), "never overwrite"; TR = 20 / 30; AT = 7.40
st = lambda n: sf.read(f"stems-r3/{n}.wav")[0]; r3, r4 = sf.read("s4-r3.wav")[0], sf.read("s4-r4.wav")[0]
def mk(f, parts): s = Scene("s4", 17.5); s.line("test", f, parts, -1.5, .18, -18, None, ["x"]); return s.lines["test"][:s.NE]
old = st("line-test"); print("old line rebuilt, worst difference to the locked stem: %.6f" % abs(mk("takes/mum-result-4.mp3", [(.15, 1.55, 7.96)]) - old).max())
a, b = C[f"mum-paper-{k}"]; new = mk(f"../s6/takes/mum-paper-{k}.mp3", [(a, b, AT + TR - .04)])
ne = st("fx-needles"); q = np.zeros_like(ne); i, j = round(9.38 * SR), round(9.72 * SR); q[i:j] = ne[i:j]                       # the click at r3 9.42 and its small room tail, ends before the next at 9.78
pre = st("voice") + st("effects") + st("room") + st("music"); L3 = limit(pre); y = limit(pre - old + new - q)
P, Q = round(7.90 * SR), round(9.95 * SR); print("unchanged mix rebuilt, worst difference to s4-r3 in the window: %.6f" % abs(L3 - r3)[P:Q].max(), "| new mix to r3 just outside the window: %.6f %.6f" % (abs(y - r3)[P - 4800:P].max(), abs(y - r3)[Q:Q + 9600].max()))
d = round(TR * SR); o = r4.copy(); w = np.ones((Q - P, 1)); f = 480; w[:f, 0] = np.linspace(0, 1, f); w[-f:, 0] = np.linspace(1, 0, f); o[P - d:Q - d] = r4[P - d:Q - d] * (1 - w) + y[P:Q] * w
sf.write(out, np.round(np.clip(o, -1, 1 - 2 ** -23) * 2 ** 23) / 2 ** 23, SR, subtype="PCM_24")
e = 20 * np.log10(np.sqrt(np.convolve(new.mean(1) ** 2, np.ones(480) / 480, "same")) + 1e-9); on = np.where(e > e.max() - 28)[0] / SR - TR; m = pl.Meter(SR, block_size=.2)
print(out, "len %.3f (r4 %.3f)" % (len(o) / SR, len(r4) / SR), "new line %.2f to %.2f" % (on[0], on[-1]), "| line LUFS new %.1f old %.1f" % (m.integrated_loudness(new), m.integrated_loudness(old)), "| mix LUFS %.2f (r4 %.2f)" % (I(o), I(r4)), "peak %.2f dB" % (20 * np.log10(abs(o).max())), "samples changed only %.2f to %.2f" % tuple(np.where((o != r4).any(1))[0][[0, -1]] / SR))
