"""Schéma zapojení focuseru ESP-Focus (ESP32-C3 Super Mini + DRV8825 na červeném shieldu + NEMA17 + SHT40).
Podle ověřeného zapojení z projektu (téma 10b §8, 9.12.2026). Styl jako schéma na stránce Hardware (třída .dia).
Používá gen_firmware.py; samostatně: python3 web/tools/fw_schema.py → /tmp/fw-schema.html (náhled)."""

T = {
 "cs": dict(c3="ESP32-C3 Super Mini", usb="USB-C → počítač Alidade (napájení a data)",
            drv="Driver DRV8825", shield="červený shield", dip="Mikrokrok (DIP)", dip_116="1/16: OFF · OFF · ON",
            vref="Vref ≈ 0,35 V", motor="NEMA17", coil_a="cívka A", coil_b="cívka B",
            psu="Zdroj 12 V", sht="SHT40", sht_sub="teplota a vlhkost", pull="4,7 kΩ",
            sel="propojka SEL", sel_sub="s propojkou = STEP/DIR", sel_free="bez propojky = ULN2003", gnd_note="Všechny GND jsou propojené (společná zem).", gnd_note_uln="Zem zdroje motoru a zem ESP32-C3 musí být společná.",
            uln="Driver ULN2003", uln_sub="deska s konektorem motoru", motor2="28BYJ-48", psu2="Zdroj 5 V nebo 12 V", psu2_sub="podle napětí motoru", cable="kabel motoru (5 vodičů)"),
 "en": dict(c3="ESP32-C3 Super Mini", usb="USB-C → Alidade computer (power and data)",
            drv="DRV8825 driver", shield="red shield", dip="Microstep (DIP)", dip_116="1/16: OFF · OFF · ON",
            vref="Vref ≈ 0.35 V", motor="NEMA17", coil_a="coil A", coil_b="coil B",
            psu="12 V supply", sht="SHT40", sht_sub="temperature and humidity", pull="4.7 kΩ",
            sel="SEL jumper", sel_sub="jumper on = STEP/DIR", sel_free="no jumper = ULN2003", gnd_note="All GND connections are joined (common ground).", gnd_note_uln="The motor supply ground and the ESP32-C3 ground must be common.",
            uln="ULN2003 driver", uln_sub="board with motor connector", motor2="28BYJ-48", psu2="5 V or 12 V supply", psu2_sub="to match the motor", cable="motor cable (5 wires)"),
}

def schema(lang, variant="stepdir"):
    d = T[lang]
    uln = variant == "uln"
    o = []
    def text(x, y, s, cls=None, anchor="start"):
        c = f' class="{cls}"' if cls else ""
        return f'<text{c} x="{x}" y="{y}" text-anchor="{anchor}">{s}</text>'
    def dot(x, y): return f'<circle class="pin" cx="{x}" cy="{y}" r="3.5"/>'
    def gnd(x, y):   # zemnicí značka, vývod nahoře v (x, y)
        return (f'<path class="ln" d="M{x} {y}v10M{x-11} {y+10}h22M{x-7} {y+15}h14M{x-3} {y+20}h6"/>')

    # ---- ESP32-C3 Super Mini (rozložení pinů jako skutečná deska, USB nahoře)
    cx, cy, cw, ch = 560, 120, 200, 330
    o.append(f'<rect class="box-a" x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="10"/>')
    o.append(f'<rect class="box" x="{cx+cw/2-22}" y="{cy-14}" width="44" height="22" rx="4"/>')
    o.append(text(cx + cw/2, cy + ch - 18, d["c3"], "t", "middle"))
    L = ["5V", "GND", "3V3", "GPIO4", "GPIO3", "GPIO2", "GPIO1", "GPIO0"]
    R = ["GPIO5", "GPIO6", "GPIO7", "GPIO8", "GPIO9", "GPIO10", "GPIO20", "GPIO21"]
    py = lambda i: cy + 40 + i * 32
    used_l = {"GND", "3V3", "GPIO4", "GPIO3", "GPIO1", "GPIO0"} if uln else {"5V", "GND", "3V3", "GPIO4", "GPIO3", "GPIO1"}
    used_r = {"GPIO6", "GPIO7", "GPIO10"}
    for i, n in enumerate(L):
        o.append(dot(cx, py(i)))
        o.append(text(cx + 12, py(i) + 4, n, "port" if n in used_l else "sub"))
    for i, n in enumerate(R):
        o.append(dot(cx + cw, py(i)))
        o.append(text(cx + cw - 12, py(i) + 4, n, "port" if n in used_r else "sub", "end"))
    # USB
    o.append(f'<path class="ln-a" d="M{cx+cw/2} {cy-14}V58"/>')
    o.append(text(cx + cw/2, 46, d["usb"], None, "middle"))

    if uln:
        # ---- Deska ULN2003
        sx, sy, sw, sh = 210, 130, 220, 290
        o.append(f'<rect class="box" x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="10"/>')
        o.append(text(sx + 18, sy + 32, d["uln"], "t"))
        o.append(text(sx + 18, sy + 52, d["uln_sub"], "sub"))
        for lab, i, cls in [("IN1", 3, "ln-a"), ("IN2", 4, "ln-a"), ("IN3", 6, "ln-a"), ("IN4", 7, "ln-a")]:
            y = py(i)
            o.append(f'<path class="{cls}" d="M{sx+sw} {y}H{cx}"/>')
            o.append(dot(sx + sw, y))
            o.append(text(sx + sw - 12, y + 4, lab, "port", "end"))
        y3 = py(2)
        o.append(f'<path class="ln" d="M{cx} {y3}H{cx-34}"/>')
        o.append(f'<rect class="net" x="{cx-78}" y="{y3-11}" width="44" height="22" rx="4"/>')
        o.append(text(cx - 56, y3 + 4, "3V3", "port", "middle"))
        # motor 28BYJ-48 (jeden kabel s 5 vodiči)
        mx, my = 14, 210
        ym = my + 52
        o.append(f'<path class="ln-a" d="M{sx} {ym}H{mx+100}"/>' + dot(sx, ym))
        o.append(f'<path class="ln-a" d="M{sx} {ym-6}H{mx+100}M{sx} {ym+6}H{mx+100}M{sx} {ym-12}H{mx+100}M{sx} {ym+12}H{mx+100}" opacity=".55"/>')
        o.append(text((sx + mx + 100) / 2, ym - 22, d["cable"].split(" (")[0], "sub", "middle"))
        o.append(text((sx + mx + 100) / 2, ym + 34, "(" + d["cable"].split(" (")[1], "sub", "middle"))
        o.append(f'<rect class="box" x="{mx}" y="{my-10}" width="100" height="124" rx="8"/>')
        o.append(f'<circle class="box" cx="{mx+50}" cy="{my+46}" r="32"/>')
        o.append(f'<circle class="hl" cx="{mx+50}" cy="{my+34}" r="6" opacity=".6"/>')
        o.append(text(mx + 50, my + 138, d["motor2"], "t", "middle"))
        # zdroj
        px, pyy = sx + 20, sy + sh + 46
        o.append(f'<rect class="box" x="{px-15}" y="{pyy}" width="210" height="52" rx="8"/>')
        o.append(text(px + 90, pyy + 23, d["psu2"], "t", "middle"))
        o.append(text(px + 90, pyy + 42, d["psu2_sub"], "sub", "middle"))
        o.append(f'<path class="ln" d="M{px+40} {pyy}V{sy+sh}"/>' + dot(px + 40, sy + sh))
        o.append(f'<path class="ln" d="M{px+140} {pyy}V{sy+sh}"/>' + dot(px + 140, sy + sh))
        o.append(text(px + 48, sy + sh + 22, "+", "port"))
        o.append(text(px + 148, sy + sh + 22, "−", "port"))
        o.append(text(px + 90, sy + sh - 14, "5–12V", "port", "middle"))
        o.append(f'<path class="ln" d="M{px+140} {sy+sh+34}H{px+240}"/>' + f'<circle class="jn" cx="{px+140}" cy="{sy+sh+34}" r="3.5"/>' + gnd(px + 240, sy + sh + 34))
        yg = py(1)
        o.append(f'<path class="ln" d="M{cx} {yg}H{cx-110}"/>' + gnd(cx - 110, yg))
    else:
        # ---- Shield s DRV8825
        sx, sy, sw, sh = 210, 130, 220, 290
        o.append(f'<rect class="box" x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="10"/>')
        o.append(text(sx + 18, sy + 32, d["drv"], "t"))
        o.append(text(sx + 18, sy + 52, d["shield"], "sub"))
        # signální a napájecí piny shieldu vpravo → C3 vlevo
        links = [("5V", 0, "ln"), ("GND", 1, "ln"), ("S", 3, "ln-a"), ("D", 4, "ln-a"), ("E", 6, "ln-a")]
        for lab, i, cls in links:
            y = py(i)
            o.append(f'<path class="{cls}" d="M{sx+sw} {y}H{cx}"/>')
            o.append(dot(sx + sw, y))
            o.append(text(sx + sw - 12, y + 4, lab, "port", "end"))
        # 3V3: návěští sítě
        y3 = py(2)
        o.append(f'<path class="ln" d="M{cx} {y3}H{cx-34}"/>')
        o.append(f'<rect class="net" x="{cx-78}" y="{y3-11}" width="44" height="22" rx="4"/>')
        o.append(text(cx - 56, y3 + 4, "3V3", "port", "middle"))
        # DIP přepínače
        dx, dy = sx + 18, sy + 92
        o.append(text(dx, dy - 10, d["dip"], "sub"))
        for k in range(3):
            x = dx + k * 30
            o.append(f'<rect class="box" x="{x}" y="{dy}" width="22" height="34" rx="3"/>')
            on = (k == 2)
            o.append(f'<rect class="{"hl" if on else "knob"}" x="{x+4}" y="{dy+(4 if on else 18)}" width="14" height="12" rx="2"/>')
            o.append(text(x + 11, dy + 50, str(k + 1), "sub", "middle"))
        o.append(text(dx, dy + 76, d["dip_116"], "sub"))
        o.append(text(dx, dy + 100, d["vref"], "sub"))
        # motor vlevo
        mx, my = 14, 210
        for k, (lab, y) in enumerate([("1", my + 10), ("2", my + 34), ("3", my + 70), ("4", my + 94)]):
            o.append(f'<path class="ln-a" d="M{sx} {y}H{mx+100}"/>')
            o.append(dot(sx, y))
        o.append(text(sx - 46, my + 26, d["coil_a"], "sub", "middle"))
        o.append(text(sx - 46, my + 86, d["coil_b"], "sub", "middle"))
        o.append(f'<rect class="box" x="{mx}" y="{my-10}" width="100" height="124" rx="8"/>')
        o.append(f'<circle class="box" cx="{mx+50}" cy="{my+46}" r="32"/>')
        o.append(f'<circle class="hl" cx="{mx+50}" cy="{my+46}" r="7" opacity=".6"/>')
        o.append(text(mx + 50, my + 138, d["motor"], "t", "middle"))
        # zdroj 12 V dole
        px, pyy = sx + 20, sy + sh + 46
        o.append(f'<rect class="box" x="{px}" y="{pyy}" width="180" height="46" rx="8"/>')
        o.append(text(px + 90, pyy + 28, d["psu"], "t", "middle"))
        o.append(f'<path class="ln" d="M{px+40} {pyy}V{sy+sh}"/>' + dot(px + 40, sy + sh))
        o.append(f'<path class="ln" d="M{px+140} {pyy}V{sy+sh}"/>' + dot(px + 140, sy + sh))
        o.append(text(px + 48, sy + sh + 22, "9V  (+)", "port"))
        o.append(text(px + 148, sy + sh + 22, "GND (−)", "port"))

    # ---- SHT40 + pull-upy
    tx, ty = 930, 150
    o.append(f'<rect class="box" x="{tx}" y="{ty}" width="164" height="160" rx="10"/>')
    o.append(text(tx + 82, ty + 128, d["sht"], "t", "middle"))
    o.append(text(tx + 82, ty + 147, d["sht_sub"], "sub", "middle"))
    sda, scl = py(1), py(2)
    vdd, sg = ty + 22, ty + 102
    # SDA / SCL
    o.append(f'<path class="ln-a" d="M{cx+cw} {sda}H{tx}"/>' + dot(tx, sda) + text(tx + 12, sda + 4, "SDA", "port"))
    o.append(f'<path class="ln-a" d="M{cx+cw} {scl}H{tx}"/>' + dot(tx, scl) + text(tx + 12, scl + 4, "SCL", "port"))
    # 3V3 lišta nahoře
    rail = 92
    o.append(f'<rect class="net" x="{cx+cw+30}" y="{rail-11}" width="44" height="22" rx="4"/>')
    o.append(text(cx + cw + 52, rail + 4, "3V3", "port", "middle"))
    o.append(f'<path class="ln" d="M{cx+cw+74} {rail}H{tx-12}V{vdd}H{tx}"/>' + dot(tx, vdd) + text(tx + 12, vdd + 4, "VDD", "port"))
    for x, y in [(cx + cw + 130, sda), (cx + cw + 95, scl)]:
        o.append(f'<path class="ln" d="M{x} {rail}V{rail+14}M{x} {rail+50}V{y}"/>')
        o.append(f'<rect class="res" x="{x-7}" y="{rail+14}" width="14" height="36" rx="2"/>')
        o.append(f'<circle class="jn" cx="{x}" cy="{rail}" r="3.5"/><circle class="jn" cx="{x}" cy="{y}" r="3.5"/>')
    o.append(text(cx + cw + 85, rail + 36, d["pull"], "sub", "end"))
    # GND čidla
    o.append(f'<path class="ln" d="M{tx} {sg}H{tx-30}"/>' + dot(tx, sg) + text(tx + 12, sg + 4, "GND", "port"))
    o.append(gnd(tx - 30, sg))
    # ---- propojka SEL: kolíky GPIO10 a GND; STEP/DIR = propojka nasazená, ULN2003 = bez propojky
    y10 = py(5)
    jx = cx + cw + 70
    o.append(f'<path class="ln" d="M{cx+cw} {y10}H{jx}"/>')
    o.append(f'<rect class="box" x="{jx}" y="{y10-9}" width="30" height="18" rx="4"/>'
             f'<circle class="jn" cx="{jx+8}" cy="{y10}" r="3"/><circle class="jn" cx="{jx+22}" cy="{y10}" r="3"/>')
    if not uln:
        o.append(f'<rect class="hl" x="{jx+3}" y="{y10-6}" width="24" height="12" rx="3" opacity=".85"/>')
    o.append(f'<path class="ln" d="M{jx+30} {y10}H{jx+60}"/>' + gnd(jx + 60, y10))
    o.append(text(jx + 15, y10 + 42, d["sel"], "port", "middle"))
    o.append(text(jx + 15, y10 + 60, d["sel_free"] if uln else d["sel_sub"], "sub", "middle"))
    # poznámka o zemi
    o.append(text(560, 520, d["gnd_note_uln"] if uln else d["gnd_note"], "sub"))
    return (f'<svg class="dia fw-sch" viewBox="0 0 1104 545" role="img" '
            f'aria-label="{d["c3"]}, {d["uln"] if uln else d["drv"]}, {d["motor2"] if uln else d["motor"]}, {d["sht"]}">{"".join(o)}</svg>')

CSS = """.dia .pin{fill:var(--space-900);stroke:var(--nebula);stroke-width:1.5}
.dia .jn{fill:var(--star-300)}
.dia .net{fill:var(--space-900);stroke:var(--nebula);stroke-width:1.25}
.dia .res{fill:var(--space-900);stroke:var(--star-300);stroke-width:1.5}
.dia .knob{fill:var(--star-300)}"""

if __name__ == "__main__":
    html = ('<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="/style.css">'
            '<link rel="stylesheet" href="/page.css"><style>' + CSS + 'body{padding:24px;background:var(--space-950)}</style></head><body>'
            + schema("cs") + '<div style="height:24px"></div>' + schema("cs", "uln") + '<div style="height:24px"></div>' + schema("en", "uln") + '</body></html>')
    import os
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public", "_fw-schema-preview.html")
    open(out, "w", encoding="utf-8").write(html); print(out)
