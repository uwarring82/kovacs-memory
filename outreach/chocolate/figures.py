"""Generate bilingual SVGs from the full 0.50 Tc model. Run from the repository root."""
import sys
from pathlib import Path
from math import log10

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from kovacs import match
from spectral import FinalModes


def svg(title, height, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 {height}" width="920" height="{height}" role="img">
<title>{title}</title>
<style>text{{font:20px sans-serif;fill:#33221c}}.bold{{font-weight:bold;font-size:23px}}</style>
<rect width="100%" height="100%" fill="#fdf8ef"/>
{body}
</svg>
'''


def paths(de):
    a, b = ("Temperieren", "Magnetgitter") if de else ("Tempering", "Spin simulation")
    labels = (("Schmelze", "Kühlen", "Erwärmen", "Erstarren"),
              ("Heiß", "Warten", "Energie passt", "Halten")) if de else (
              ("Melt", "Cool", "Reheat", "Set"),
              ("Hot", "Wait", "Energy matches", "Hold"))
    axis = "Temperatur" if de else "Temperature"
    time = "Zeit →" if de else "Time →"
    body = '<path d="M460 18V275" stroke="#dacbb7"/>'
    for k, (title, color, line) in enumerate([
            (a, "#a44826", "M61 79 H152 L192 214 H222 L291 151 H336 L409 227"),
            (b, "#056760", "M61 79 H127 V214 H263 V151 H409")]):
        body += f'''<g transform="translate({k*460} 0)">
<text x="54" y="36" class="bold">{title}</text>
<path d="M49 55V246H424" stroke="#755f51" fill="none"/>
<text transform="translate(30 220) rotate(-90)">{axis}</text>
<text x="335" y="274">{time}</text>
<path d="{line}" fill="none" stroke="{color}" stroke-width="5" stroke-linejoin="round"/>
'''
        coords = [(61,110),(151,236),(238,135),(290,232)] if not k else [
                  (61,110),(153,236),(191,126),(329,183)]
        for label, (x, y) in zip(labels[k], coords):
            body += f'<text x="{x}" y="{y}">{label}</text>\n'
        body += '</g>'
    return svg(a + " / " + b, 290, body)


def energy(de, times, values):
    title = "Magnetgitter · Energieabweichung pro Magnet (10⁻³ J)" if de else (
        "Spin simulation · Energy excess per spin (10⁻³ J)")
    axis = "Sweeps nach dem Umschalten" if de else "Sweeps after the switch"
    x = lambda t: 70 + 160*log10(t*10)
    y = lambda v: 300 - 57*v*1000
    body = f'<text x="40" y="40" class="bold">{title}</text>\n'
    for i in range(5):
        h = y(i/1000)
        body += f'<path d="M70 {h}h800" stroke="#dacbb7"/><text x="40" y="{h+7}">{i}</text>\n'
    for i in range(-1, 5):
        tick = str(10**i).replace(".", "," if de else ".")
        body += f'<text text-anchor="middle" x="{x(10**i)}" y="332">{tick}</text>\n'
    points = " ".join(f"{x(t):.2f},{y(v):.2f}" for t,v in zip(times,values))
    body += f'''<polyline points="{points}" stroke="#056760" stroke-width="5" fill="none"/>
<text x="470" y="374" text-anchor="middle">{axis}</text>'''
    return svg(title, 395, body)


if __name__ == "__main__":
    modes = FinalModes()
    n = np.unique(np.geomspace(2, 160000, 500).round().astype(int))
    data = modes.excess(modes.coefficients(match()[2]), n)
    for lang in ("de", "en"):
        for name, image in [("paths", paths(lang=="de")), ("energy", energy(lang=="de", n/16, data))]:
            target = HERE / f"{name}-{lang}.svg"
            if "--check" in sys.argv:
                if target.read_text(encoding="utf-8") != image:
                    raise ValueError(f"Stale figure: {target}")
            else:
                target.write_text(image, encoding="utf-8")
