"""Ilustrace zařízení pro karty na stránce Hardware (gen_hardware.py).
Kreslí se čárou ve stylu webu, barvy jen přes třídy v page.css (.ill …):
  f = plocha těla, d = tmavá plocha (sklo, displej), a = modrý nádech, s = jen čára,
  g = vedlejší čára (šedá), t = plná modrá (LED, pixely, text na displeji).
viewBox 240 × 150, předmět zhruba uprostřed."""

ILL = {
# Paralaktická montáž (německý typ): trojnožka, hlava, osa RA šikmo k pólu, protizávaží, dalekohled.
"montaz": '''
<g transform="translate(-26 2)"><path class="g" d="M118 124 L86 148 M118 124 L150 148 M118 124 V148"/>
<rect class="f" x="96" y="116" width="44" height="9" rx="2"/>
<rect class="f" x="103" y="100" width="30" height="17" rx="3"/>
<g transform="rotate(-40 132 86)">
  <rect class="f" x="104" y="74" width="56" height="24" rx="5"/>
  <circle class="a" cx="120" cy="86" r="7"/>
</g>
<g transform="rotate(50 158 68)">
  <rect class="f" x="128" y="57" width="60" height="22" rx="5"/>
  <circle class="a" cx="172" cy="68" r="6"/>
</g>
<g transform="rotate(-40 132 44)">
  <rect class="a" x="110" y="40" width="44" height="8" rx="2"/>
  <path class="g" d="M114 36 H150"/>
</g>
<path class="s" d="M178 92 L208 128"/>
<g transform="rotate(50 199 117)"><rect class="a" x="194" y="103" width="11" height="30" rx="3"/></g></g>''',

# Zrcadlovka Canon EOS zepředu: tělo s gripem, hledáčkový hrbol, bajonet, volič, spoušť.
"canon": '''
<path class="f" d="M58 58 Q58 50 66 50 H100 L108 34 H140 L148 50 H178 Q186 50 186 58 V114 Q186 122 178 122 H66 Q58 122 58 114 Z"/>
<path class="s" d="M84 52 V120"/>
<rect class="g" x="114" y="28" width="20" height="5" rx="1"/>
<ellipse class="f" cx="73" cy="47" rx="11" ry="4"/>
<ellipse class="a" cx="95" cy="48" rx="5" ry="2.5"/>
<circle class="f" cx="126" cy="88" r="27"/>
<circle class="d" cx="126" cy="88" r="20"/>
<path class="g" d="M112 84 H140 V94 H112 Z"/>
<circle class="t" cx="126" cy="64" r="1.8"/>
<path class="g" d="M162 62 H174 M162 68 H170"/>''',

# Pointační dalekohled s malou pointační kamerou vzadu a kabelem USB.
"pointace": '''
<rect class="f" x="40" y="62" width="104" height="24" rx="4"/>
<rect class="f" x="28" y="57" width="26" height="34" rx="4"/>
<ellipse class="d" cx="29" cy="74" rx="3" ry="13"/>
<rect class="a" x="74" y="55" width="8" height="38" rx="2"/>
<rect class="a" x="112" y="55" width="8" height="38" rx="2"/>
<rect class="g" x="66" y="93" width="62" height="6" rx="1"/>
<rect class="f" x="144" y="67" width="12" height="14" rx="2"/>
<rect class="f" x="156" y="60" width="42" height="28" rx="7"/>
<path class="s" d="M168 60 V88 M176 60 V88"/>
<circle class="t" cx="190" cy="67" r="1.8"/>
<path class="s" d="M198 76 C214 76 212 104 226 110"/>''',

# Motorové ostření: konec tubusu, výtah, krokový motor 28BYJ-48 (kulatý s oušky) na knoflíku, kabel k řídicí jednotce.
"focuser": '''
<rect class="f" x="12" y="44" width="78" height="52" rx="4"/>
<path class="g" d="M12 56 H90 M12 84 H90"/>
<rect class="f" x="90" y="54" width="54" height="32" rx="3"/>
<rect class="f" x="144" y="61" width="44" height="18" rx="2"/>
<rect class="d" x="188" y="63" width="12" height="14" rx="2"/>
<circle class="f" cx="117" cy="44" r="6"/><path class="s" d="M117 50 V54"/>
<path class="s" d="M117 86 V96"/>
<rect class="g" x="98" y="96" width="38" height="6" rx="1"/>
<path class="f" d="M92 116 H100 A20 20 0 0 1 134 116 H142 A5 5 0 0 1 142 126 H134 A20 20 0 0 1 100 126 H92 A5 5 0 0 1 92 116 Z"/>
<circle class="g" cx="95" cy="121" r="2"/><circle class="g" cx="139" cy="121" r="2"/>
<circle class="a" cx="117" cy="113" r="5"/>
<path class="s" d="M117 138 C117 146 150 146 168 140"/>
<rect class="a" x="168" y="126" width="44" height="22" rx="4"/>
<circle class="t" cx="204" cy="133" r="1.8"/>''',

# PoleMaster: pohled zepředu — kulaté tělo, okénko s čipem, šrouby, kabel USB.
"polemaster": '''
<circle class="f" cx="120" cy="75" r="50"/>
<circle class="g" cx="120" cy="75" r="44"/>
<circle class="a" cx="120" cy="75" r="34"/>
<circle class="d" cx="120" cy="75" r="26"/>
<rect class="a" x="106" y="65" width="28" height="20" rx="1.5"/>
<circle class="s" cx="120" cy="29" r="2"/><circle class="s" cx="120" cy="121" r="2"/>
<circle class="s" cx="74" cy="75" r="2"/><circle class="s" cx="166" cy="75" r="2"/>
<path class="s" d="M160 108 C176 124 196 128 214 128"/>''',

# Gamepad 8BitDo Zero 2: malý zaoblený ovladač, kříž vlevo, čtyři tlačítka vpravo.
"gamepad": '''
<path class="g" d="M84 50 Q92 42 104 46 M156 50 Q148 42 136 46"/>
<rect class="f" x="66" y="48" width="108" height="62" rx="20"/>
<path class="a" d="M88 72 H96 V64 H104 V72 H112 V80 H104 V88 H96 V80 H88 Z"/>
<circle class="a" cx="150" cy="66" r="5.5"/>
<circle class="a" cx="140" cy="76" r="5.5"/>
<circle class="a" cx="160" cy="76" r="5.5"/>
<circle class="a" cx="150" cy="86" r="5.5"/>
<rect class="s" x="110" y="94" width="9" height="4" rx="2"/>
<rect class="s" x="122" y="94" width="9" height="4" rx="2"/>
<circle class="t" cx="120" cy="58" r="1.6"/>''',

# Modul OLED SSD1306: deska s otvory, čtyři piny, displej s textem jako na sestavě.
"oled": '''
<rect class="f" x="62" y="34" width="116" height="88" rx="5"/>
<circle class="g" cx="70" cy="42" r="3"/><circle class="g" cx="170" cy="42" r="3"/>
<circle class="g" cx="70" cy="114" r="3"/><circle class="g" cx="170" cy="114" r="3"/>
<circle class="s" cx="105" cy="41" r="2.5"/><circle class="s" cx="115" cy="41" r="2.5"/>
<circle class="s" cx="125" cy="41" r="2.5"/><circle class="s" cx="135" cy="41" r="2.5"/>
<rect class="d" x="74" y="52" width="92" height="58" rx="2"/>
<rect class="s" x="80" y="58" width="9" height="9"/><rect class="s" x="92" y="58" width="9" height="9"/>
<rect class="t" x="104" y="58" width="9" height="9"/><rect class="s" x="116" y="58" width="9" height="9"/>
<rect class="t" x="80" y="74" width="46" height="4" rx="1"/>
<rect class="t" x="80" y="84" width="30" height="4" rx="1"/><rect class="t" x="114" y="84" width="4" height="4"/>
<rect class="s" x="80" y="96" width="70" height="6" rx="1"/><rect class="t" x="80" y="96" width="48" height="6" rx="1"/>''',

# Malý USB WiFi modul (bez antény): kovový konektor USB a černé tělo s LED.
"wifi": '''
<rect class="g" x="58" y="64" width="44" height="26" rx="2"/>
<rect class="s" x="68" y="71" width="8" height="5"/><rect class="s" x="84" y="71" width="8" height="5"/>
<rect class="f" x="100" y="56" width="78" height="42" rx="8"/>
<circle class="t" cx="166" cy="66" r="2"/>
<path class="s" d="M126 72 a14 14 0 0 1 22 0 M131 78 a7 7 0 0 1 12 0"/>
<circle class="t" cx="137" cy="84" r="1.8"/>''',

# Chlazená astrokamera CMOS, šikmo: válec, přední závit s okénkem a čipem, žebra vzadu, kabel.
"cmos": '''
<path class="f" d="M86 40 H170 A16 36 0 0 1 170 112 H86 Z"/>
<path class="s" d="M150 40 A16 36 0 0 1 150 112 M138 40 A16 36 0 0 1 138 112 M126 40 A16 36 0 0 1 126 112"/>
<ellipse class="f" cx="86" cy="76" rx="16" ry="36"/>
<ellipse class="a" cx="80" cy="76" rx="11" ry="24"/>
<ellipse class="d" cx="76" cy="76" rx="7" ry="16"/>
<rect class="a" x="73" y="70" width="6" height="12" rx="1"/>
<circle class="t" cx="104" cy="50" r="1.8"/>
<path class="s" d="M180 92 C196 112 204 124 222 126"/>''',
# Desky (schematicky, shora): stejný obrys, otvory a 40pin konektor; liší se rozložením konektorů.
# Rock Pi 4A: modul eMMC vlevo, Ethernet vpravo nahoře, dole USB-C, plné HDMI a audio. USB3 modrým nádechem.
"rockpi": '''
<rect class="f" x="26" y="20" width="172" height="112" rx="6"/>
<circle class="g" cx="34" cy="28" r="3"/><circle class="g" cx="150" cy="28" r="3"/>
<circle class="g" cx="34" cy="124" r="3"/><circle class="g" cx="150" cy="124" r="3"/>
<rect class="a" x="44" y="24" width="98" height="10" rx="1.5"/>
<path class="g" d="M49 29 H137" stroke-dasharray="1.5 3.4"/>

<rect class="a" x="74" y="56" width="30" height="30" rx="2"/>
<rect class="s" x="110" y="58" width="16" height="26" rx="1.5"/>
<rect class="d" x="44" y="52" width="20" height="38" rx="2"/>
<rect class="f" x="166" y="36" width="40" height="26" rx="2"/>
<rect class="f" x="170" y="68" width="36" height="22" rx="2"/><path class="s" d="M176 79 H200"/>
<rect class="f" x="170" y="96" width="36" height="22" rx="2"/><rect class="a" x="170" y="96" width="36" height="22" rx="2"/><path class="s" d="M176 107 H200"/>
<rect class="f" x="52" y="120" width="16" height="16" rx="3"/>
<rect class="f" x="90" y="120" width="26" height="16" rx="2"/>
<circle class="f" cx="134" cy="128" r="6"/>
''',
# Raspberry Pi 5: konektor PCIe vlevo, čip RP1, Ethernet vpravo dole, dole USB-C, 2× micro HDMI a tlačítko.
"rpi5": '''
<rect class="f" x="26" y="20" width="172" height="112" rx="6"/>
<circle class="g" cx="34" cy="28" r="3"/><circle class="g" cx="150" cy="28" r="3"/>
<circle class="g" cx="34" cy="124" r="3"/><circle class="g" cx="150" cy="124" r="3"/>
<rect class="a" x="44" y="24" width="98" height="10" rx="1.5"/>
<path class="g" d="M49 29 H137" stroke-dasharray="1.5 3.4"/>

<rect class="a" x="78" y="54" width="34" height="34" rx="3"/>
<rect class="s" x="118" y="60" width="16" height="22" rx="1.5"/>
<rect class="s" x="56" y="96" width="14" height="14" rx="1.5"/>
<rect class="d" x="26" y="50" width="8" height="40" rx="1"/>
<rect class="f" x="170" y="36" width="36" height="22" rx="2"/><path class="s" d="M176 47 H200"/>
<rect class="f" x="170" y="64" width="36" height="22" rx="2"/><rect class="a" x="170" y="64" width="36" height="22" rx="2"/><path class="s" d="M176 75 H200"/>
<rect class="f" x="166" y="92" width="40" height="26" rx="2"/>
<rect class="f" x="46" y="120" width="16" height="16" rx="3"/>
<rect class="f" x="74" y="122" width="14" height="12" rx="2"/>
<rect class="f" x="96" y="122" width="14" height="12" rx="2"/>
<circle class="s" cx="124" cy="126" r="3.5"/>
''',

# SD karta (stránka Ke stažení, zápis obrazu): karta se seříznutým rohem, kontakty, štítek; vedle obraz .img.xz a šipka.
# Přenos systému ze SD karty na modul eMMC (stránka Instalace): SD karta, šipka, modul eMMC s čipem a konektorem.
"emmc": '''
<path class="f" d="M34 30 H68 L80 42 V106 Q80 112 74 112 H40 Q34 112 34 106 Z"/>
<path class="g" d="M43 32 V43 M50 32 V43 M57 32 V43 M64 34 V43"/>
<rect class="a" x="42" y="62" width="30" height="26" rx="3"/>
<path class="s" d="M92 71 H136 M128 63 L136 71 L128 79"/>
<rect class="f" x="150" y="38" width="62" height="68" rx="4"/>
<circle class="g" cx="157" cy="45" r="2.5"/><circle class="g" cx="205" cy="45" r="2.5"/>
<rect class="a" x="163" y="50" width="36" height="32" rx="2"/>
<path class="g" d="M170 58 H192 M170 66 H186"/>
<rect class="d" x="158" y="90" width="46" height="9" rx="1.5"/>
<path class="g" d="M163 92.5 V96.5 M169 92.5 V96.5 M175 92.5 V96.5 M181 92.5 V96.5 M187 92.5 V96.5 M193 92.5 V96.5 M199 92.5 V96.5"/>
<text class="t" x="57" y="130" text-anchor="middle" font-size="12" font-weight="600" letter-spacing="1">SD</text>
<text class="t" x="181" y="130" text-anchor="middle" font-size="12" font-weight="600" letter-spacing="1">eMMC</text>''',

"sdkarta": '''
<path class="f" d="M40 34 H78 L92 48 V118 Q92 124 86 124 H46 Q40 124 40 118 Z" transform="translate(96 0)"/>
<g transform="translate(96 0)"><path class="g" d="M50 36 V48 M58 36 V48 M66 36 V48 M74 38 V48"/>
<rect class="a" x="48" y="70" width="36" height="30" rx="3"/>
<path class="s" d="M54 80 H78 M54 88 H70"/></g>
<rect class="d" x="22" y="56" width="52" height="40" rx="4"/>
<path class="g" d="M30 66 H62 M30 74 H54 M30 82 H58"/>
<path class="s" d="M84 76 H122 M114 68 L122 76 L114 84"/>''',
}
