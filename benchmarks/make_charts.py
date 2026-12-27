"""Draws the benchmark charts and fills the tables in BENCHMARKS.md. Every number comes from results.json.

usage: python benchmarks/make_charts.py [--fonts DIR] [--browser PATH]
  --fonts    folder with SpaceGrotesk.ttf and IBM-Plex-Mono-Regular.ttf (system fonts otherwise)
  --browser  Chrome or Edge executable, used headless to turn the page into a PNG
"""
import argparse, json, re, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODELS = json.loads((HERE / "results.json").read_text(encoding="utf-8"))["models"]
SETS = ["Set14", "BSD100", "Urban100"]
METRICS = [("lpips", "LPIPS", "lower is better", 4), ("psnr_y", "PSNR-Y", "higher is better", 2), ("ssim_y", "SSIM-Y", "higher is better", 4)]
THEMES = {
    "dark": dict(bg="#190D26", card="#241533", ink="#FFFAF6", mut="#C9BBDB", win="#C77BFF", win2="#9A5CCB", other="#75678A", track="#2E1D40", on="#190D26"),
    "light": dict(bg="#FFFFFF", card="#F6F2FB", ink="#190D26", mut="#5D5170", win="#7640F3", win2="#A585F5", other="#A79DB5", track="#EEE8F6", on="#FFFFFF"),
}
W = 880  # the width GitHub shows a README image at, so text is drawn at its real size

ours = lambda m: m.startswith("Winky")
val = lambda m, s, k: MODELS[m]["datasets"].get(s, {}).get(k)


def ranked(s, k, names=None):
    """Models measured on a dataset, best first."""
    have = [m for m in (names or MODELS) if val(m, s, k) is not None]
    return sorted(have, key=lambda m: val(m, s, k), reverse=k != "lpips")


def speeds():
    """Only the models timed on the same 448x448 tile, fastest first."""
    return sorted(((m, d["gpu_448_ms"]) for m, d in MODELS.items() if d.get("gpu_448_ms")), key=lambda x: x[1])


def bar(m, v, top, text, best):
    colour = "win" if m.endswith("Detailed") else "win2" if ours(m) else "other"
    return (f'<div class="row{" us" if ours(m) else ""}"><div class="name">{m}{"<i>#1</i>" if best else ""}</div>'
            f'<div class="line"><div class="track"><b class="{colour}" style="width:{v / top * 100:.2f}%"></b></div><span>{text}</span></div></div>')


def average(m): return sum(val(m, s, "lpips") for s in SETS) / len(SETS)


def ranking():
    """One row per model measured on all three datasets, lowest average LPIPS first."""
    order = sorted((m for m in MODELS if m != "Bicubic" and all(val(m, s, "lpips") for s in SETS)), key=average); assert order[0] == "Winky V2 Detailed"  # the title depends on it
    ms = dict(speeds()); slow = max(ms.values()); top = max(map(average, order)); rows = ""; other = ""
    for i, m in enumerate(order):
        colour = "win" if m.endswith("Detailed") else "win2" if ours(m) else "other"
        cell = lambda v, full, text: f'<div class="line"><div class="track"><b class="{colour}" style="width:{min(1, v / full) * 100:.2f}%"></b></div><span>{text}</span></div>'
        if m not in ms: other = f"<br>{m} was timed on a smaller tile (256×256) because of memory, so its bar runs off the scale."
        time = ms.get(m) or MODELS[m]["gpu_measured_ms"]
        rows += (f'<div class="rank{" us" if ours(m) else ""}{" first" if i == 0 else ""}"><div class="pos">{i + 1}</div>'
                 f'<div class="who">{m}{"<i>Best quality</i>" if i == 0 else ""}</div>{cell(average(m), top, f"{average(m):.3f}")}{cell(time, slow, f"{time:,.0f} ms" + ("" if m in ms else "*"))}</div>')
    return (f"<h1>Winky V2 takes the overall lead, up to {int(slow / ms['Winky V2 Fast'])}× faster</h1><p>Shorter bar = better, in both columns.</p>"
            f'<div class="rank head"><div></div><div></div><div>Visual error<small>LPIPS, average of 3 benchmarks</small></div><div>Time<small>one 448×448 tile, GTX 1660 Ti</small></div></div>{rows}'
            f"<footer>Benchmarks: Set14, BSD100 and Urban100.{other.replace('<br>', '<br>* ')}</footer>"), 232 + 36 + 56 * (len(order) - 1) + 92


def quality():
    names = [m for m in MODELS if m != "Bicubic"]; top = max(val(m, s, "lpips") for s in SETS for m in ranked(s, "lpips", names)); panels = ""; first = []
    for s in SETS:
        order = ranked(s, "lpips", names)
        if ours(order[0]): first.append(s)
        panels += f"<section><h2>{s}</h2>" + "".join(bar(m, val(m, s, "lpips"), top, f"{val(m, s, 'lpips'):.4f}", i == 0) for i, m in enumerate(order)) + "</section>"
    return (f"<h1>Lowest visual error on {' and '.join(first)}</h1>"
            f"<p>LPIPS. Shorter bar = better. Best on top.</p>"
            f'<div class="panels">{panels}</div>'), 512


CSS = """
*{box-sizing:border-box;margin:0}html,body{overflow:hidden}
body{width:880px;background:var(--bg);color:var(--ink);font:500 14px 'Space Grotesk','Segoe UI',sans-serif;padding:32px 32px 24px}
h1{font-size:30px;line-height:1.15;font-weight:700;letter-spacing:-.6px}p{font-size:16px;color:var(--mut);margin:8px 0 24px}
small{display:block;font-size:13px;font-weight:500;color:var(--mut)}footer{font-size:13px;color:var(--mut);margin-top:20px}
.rank{display:grid;grid-template-columns:34px 200px minmax(0,1fr) minmax(0,1.12fr);column-gap:20px;align-items:center;height:52px;padding:0 16px;margin:0 -16px 4px;border-radius:12px;font-size:17px;color:var(--mut)}
.rank.us{color:var(--ink);font-weight:700}.rank .pos{font-size:22px;font-weight:700;text-align:center}.rank .track{height:20px}.rank .line span{width:56px;white-space:nowrap;text-align:right;font-size:18px}.rank .line:last-child span{width:98px}
.rank.first{background:var(--card);height:88px;font-size:20px;box-shadow:inset 0 0 0 2px var(--win)}.first .pos{font-size:38px;color:var(--win)}.first .track{height:28px}
.who i{display:block;font-style:normal;font-size:14px;color:var(--win)}.rank.head{height:46px;font-size:18px;font-weight:700;color:var(--ink);align-items:start}
.panels{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}h2{font-size:19px;margin-bottom:12px}
.name{font-size:14px;color:var(--mut);display:flex;align-items:center;gap:7px;height:20px}.us .name{color:var(--ink);font-weight:700}
.name i{font-style:normal;font-size:12px;font-weight:700;background:var(--ink);color:var(--bg);border-radius:5px;padding:0 6px;line-height:17px}
.line{display:flex;align-items:center;gap:9px}.row{margin-bottom:8px}.track{flex:1;height:12px;background:var(--track);border-radius:0 4px 4px 0}
.track b{display:block;height:100%;border-radius:0 4px 4px 0}.win{background:var(--win)}.win2{background:var(--win2)}.other{background:var(--other)}
.line span{font:500 14px 'IBM Plex Mono',Consolas,monospace;color:var(--mut)}.us .line span{color:var(--ink);font-weight:700}
"""


def draw(job):
    name, (body, height), theme, fonts, browser = job
    face = "".join(f"@font-face{{font-family:'{n}';src:url('{(fonts / f).resolve().as_uri()}');font-weight:{w}}}"
                   for n, f, w in [("Space Grotesk", "SpaceGrotesk.ttf", "300 700"), ("IBM Plex Mono", "IBM-Plex-Mono-Regular.ttf", "400 700")]) if fonts else ""
    root = ":root{" + "".join(f"--{k}:{v};" for k, v in THEMES[theme].items()) + "}"
    out = HERE / f"{name}-{theme}.png"
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        page = Path(tmp) / "page.html"
        page.write_text(f"<!doctype html><meta charset=utf-8><style>{face}{root}{CSS}</style>{body}", encoding="utf-8")
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={tmp}/profile",
                        "--force-device-scale-factor=2", f"--window-size={W},{height}", f"--screenshot={out}", page.as_uri()], check=True, capture_output=True, timeout=50)
    return out.name


def tables():
    """One narrow table per metric, sorted by quality, best value of each column in bold."""
    out = []
    for k, n, hint, d in METRICS:
        best = {s: ranked(s, k)[0] for s in SETS}
        cell = lambda m, s: "not run" if val(m, s, k) is None else (f"**{val(m, s, k):.{d}f}**" if best[s] == m else f"{val(m, s, k):.{d}f}")
        out += [f"### {n} ({hint})", "", "| Model | " + " | ".join(SETS) + " |", "| :--- |" + " ---: |" * len(SETS)]
        out += [f"| {'**' + m + '**' if ours(m) else m} | " + " | ".join(cell(m, s) for s in SETS) + " |" for m in ranked("BSD100", k)] + [""]
    ref = MODELS["Real-ESRGAN x4plus"]["gpu_448_ms"]
    out += ["### Speed and size", "", "| Model | 448×448 tile | vs Real-ESRGAN x4plus | Params | FP32 weights |", "| :--- | ---: | ---: | ---: | ---: |"]
    fp32 = {"Winky V2 Detailed": 38.97, "Winky V2 Fast": 6.17}  # safetensors in weights/
    for m, v in speeds():
        ratio = "reference" if m == "Real-ESRGAN x4plus" else "same speed" if abs(ref / v - 1) < .02 else f"{ref / v:.1f}× faster"
        out.append(f"| {'**' + m + '**' if ours(m) else m} | {v:,.1f} ms | {ratio} | {MODELS[m]['params_m']:.2f}M | {fp32.get(m, MODELS[m]['size_mb_note']):.1f} MiB |")
    h = MODELS["HAT-L (Nomos8k)"]
    out.append(f"| HAT-L (Nomos8k) | {h['gpu_measured_ms']:,.1f} ms at 256×256 | not comparable | {h['params_m']:.2f}M | {h['size_mb_note']:.1f} MiB |")
    return "\n".join(out)


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--fonts", type=Path)
    a.add_argument("--browser", default=r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"); a = a.parse_args()
    jobs = [(n, f(), t, a.fonts, a.browser) for n, f in [("ranking", ranking), ("quality", quality)] for t in THEMES]
    with ThreadPoolExecutor(3) as pool: print(*pool.map(draw, jobs), sep="\n")
    doc = HERE.parent / "BENCHMARKS.md"; text = doc.read_text(encoding="utf-8")
    new, n = re.subn(r"(<!-- tables:start -->\n).*?(<!-- tables:end -->)", lambda m: m[1] + tables() + "\n" + m[2], text, flags=re.S)
    assert n == 1, "BENCHMARKS.md needs the tables:start / tables:end markers"
    doc.write_text(new, encoding="utf-8", newline="\n")
