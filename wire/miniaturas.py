"""Miniaturas SVG de los tipos (para la galería de la web y del escritorio). Python puro; `currentColor` para la tinta."""

from __future__ import annotations

COBRE = "#c8892b"
_CAB = 'viewBox="0 0 120 60" width="120" height="60" role="img" fill="none" stroke-linecap="round" stroke-linejoin="round"'

MINIATURAS = {
    "dipolo": f'''<svg {_CAB}>
<line x1="10" y1="22" x2="53" y2="22" stroke="{COBRE}" stroke-width="3"/><line x1="67" y1="22" x2="110" y2="22" stroke="{COBRE}" stroke-width="3"/>
<rect x="53" y="17" width="14" height="10" rx="2" stroke="currentColor" stroke-width="1.4"/>
<line x1="60" y1="27" x2="60" y2="54" stroke="currentColor" stroke-width="2.6"/></svg>''',
    "jpole": f'''<svg {_CAB}>
<path d="M12 14 H108" stroke="{COBRE}" stroke-width="3"/><path d="M12 14 V34 H62" stroke="{COBRE}" stroke-width="3"/>
<circle cx="24" cy="14" r="1.8" stroke="currentColor" stroke-width="1.2"/><circle cx="24" cy="34" r="1.8" stroke="currentColor" stroke-width="1.2"/>
<line x1="24" y1="36" x2="24" y2="56" stroke="currentColor" stroke-width="2.6"/></svg>''',
    "manga": f'''<svg {_CAB}>
<line x1="8" y1="30" x2="64" y2="30" stroke="currentColor" stroke-width="2.6"/>
<rect x="26" y="24" width="38" height="12" rx="2" stroke="currentColor" stroke-width="1.4"/>
<line x1="64" y1="30" x2="112" y2="30" stroke="{COBRE}" stroke-width="3"/></svg>''',
    "coco": f'''<svg {_CAB}>
<line x1="6" y1="32" x2="16" y2="32" stroke="currentColor" stroke-width="2.4"/>
<rect x="16" y="27" width="20" height="10" rx="1.5" fill="currentColor" fill-opacity=".85" stroke="currentColor"/>
<rect x="38" y="27" width="20" height="10" rx="1.5" fill="currentColor" fill-opacity=".45" stroke="currentColor"/>
<rect x="60" y="27" width="20" height="10" rx="1.5" fill="currentColor" fill-opacity=".85" stroke="currentColor"/>
<rect x="82" y="27" width="20" height="10" rx="1.5" fill="currentColor" fill-opacity=".45" stroke="currentColor"/>
<line x1="102" y1="32" x2="114" y2="32" stroke="{COBRE}" stroke-width="3"/></svg>''',
    "jpole_koch": f'''<svg {_CAB}>
<path d="M12 12 V40 H64" stroke="{COBRE}" stroke-width="3"/>
<path d="M12 12 H50 L56 6 L62 12 L68 6 L74 12 L80 18 L86 12 L92 6 L98 12 L104 6 L110 12" stroke="{COBRE}" stroke-width="3"/>
<circle cx="24" cy="12" r="1.8" stroke="currentColor" stroke-width="1.2"/><circle cx="24" cy="40" r="1.8" stroke="currentColor" stroke-width="1.2"/>
<line x1="24" y1="42" x2="24" y2="57" stroke="currentColor" stroke-width="2.6"/></svg>''',
    "discone": f'''<svg {_CAB}>
<line x1="60" y1="14" x2="60" y2="20" stroke="currentColor" stroke-width="2.4"/>
<path d="M28 14 H92" stroke="{COBRE}" stroke-width="3"/><path d="M34 11 L60 14 L86 11" stroke="{COBRE}" stroke-width="2"/>
<path d="M60 20 L28 52 M60 20 L92 52 M60 20 L44 52 M60 20 L76 52" stroke="{COBRE}" stroke-width="2.4"/>
<path d="M26 52 H94" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/></svg>''',
    "gp": f'''<svg {_CAB}>
<line x1="60" y1="8" x2="60" y2="32" stroke="{COBRE}" stroke-width="3"/>
<path d="M60 32 L28 52 M60 32 L92 52 M60 32 L44 54 M60 32 L76 54" stroke="{COBRE}" stroke-width="2.4"/>
<rect x="55" y="31" width="10" height="5" rx="1" stroke="currentColor" stroke-width="1.3"/></svg>''',
    "colineal": f'''<svg {_CAB}>
<line x1="60" y1="4" x2="60" y2="13" stroke="{COBRE}" stroke-width="3"/>
<path d="M60 13 l-4 2 8 3 -8 3 8 3 -4 2" stroke="currentColor" stroke-width="1.4"/>
<line x1="60" y1="26" x2="60" y2="34" stroke="{COBRE}" stroke-width="3"/>
<path d="M60 34 l-4 1.5 8 2.5 -8 2.5 4 1.5" stroke="currentColor" stroke-width="1.4"/>
<line x1="60" y1="42" x2="60" y2="46" stroke="{COBRE}" stroke-width="3"/>
<path d="M60 46 L40 56 M60 46 L80 56" stroke="{COBRE}" stroke-width="2.4"/></svg>''',
    "colineal_bibanda": f'''<svg {_CAB}>
<line x1="60" y1="4" x2="60" y2="14" stroke="{COBRE}" stroke-width="3"/>
<path d="M60 14 l-4 1.5 8 2.5 -8 2.5 4 1.5" stroke="currentColor" stroke-width="1.4"/><path d="M54 25 h12 M54 28 h12" stroke="{COBRE}" stroke-width="1.6"/>
<line x1="60" y1="31" x2="60" y2="44" stroke="{COBRE}" stroke-width="3"/>
<path d="M60 44 L40 56 M60 44 L80 56" stroke="{COBRE}" stroke-width="2.4"/></svg>''',
    "vinv": f'''<svg {_CAB}>
<path d="M60 10 L18 48 M60 10 L102 48" stroke="{COBRE}" stroke-width="3"/>
<rect x="55" y="7" width="10" height="6" rx="1.5" stroke="currentColor" stroke-width="1.3"/>
<line x1="60" y1="3" x2="60" y2="9" stroke="currentColor" stroke-width="2"/></svg>''',
    "yagi": f'''<svg {_CAB}>
<line x1="12" y1="30" x2="108" y2="30" stroke="currentColor" stroke-width="1.6"/>
<line x1="26" y1="8" x2="26" y2="52" stroke="{COBRE}" stroke-width="3"/>
<line x1="58" y1="14" x2="58" y2="46" stroke="{COBRE}" stroke-width="3"/><line x1="64" y1="14" x2="64" y2="46" stroke="{COBRE}" stroke-width="3"/>
<line x1="94" y1="18" x2="94" y2="42" stroke="{COBRE}" stroke-width="3"/></svg>''',
    "yagi_apilada": f'''<svg {_CAB}>
<path d="M10 16 H110 M10 44 H110" stroke="currentColor" stroke-width="1.4"/>
<path d="M22 10 V22 M44 12 V20 M62 12 V20 M80 13 V19 M98 14 V18 M22 38 V50 M44 40 V48 M62 40 V48 M80 41 V47 M98 42 V46" stroke="{COBRE}" stroke-width="3"/>
<path d="M44 16 H30 V44 H44" stroke="#b44a3a" stroke-width="1.2" stroke-dasharray="3 2" fill="none"/></svg>''',
    "halo": f'''<svg {_CAB}>
<path d="M82 24 A24 24 0 1 0 82 36" stroke="{COBRE}" stroke-width="3" fill="none"/>
<path d="M36 30 H14" stroke="#b44a3a" stroke-width="1.6"/></svg>''',
    "delta": f'''<svg {_CAB}>
<path d="M28 50 H54 M66 50 H92 M28 50 L60 8 L92 50" stroke="{COBRE}" stroke-width="3" fill="none"/>
<path d="M54 50 H66" stroke="currentColor" stroke-width="1.2" stroke-dasharray="2 2"/></svg>''',
    "apilados": f'''<svg {_CAB}>
<path d="M30 8 H62 M30 22 H62 M30 38 H62 M30 52 H62" stroke="{COBRE}" stroke-width="3"/>
<path d="M46 8 H82 M46 22 H82 M46 38 H82 M46 52 H82 M82 8 V52" stroke="#b44a3a" stroke-width="1.2" stroke-dasharray="3 2" fill="none"/>
<circle cx="82" cy="30" r="2.4" stroke="currentColor" stroke-width="1.2" fill="none"/></svg>''',
    "quad": f'''<svg {_CAB}>
<rect x="38" y="12" width="36" height="36" stroke="{COBRE}" stroke-width="3" fill="none"/>
<rect x="46" y="8" width="38" height="38" stroke="#b44a3a" stroke-width="2.4" fill="none" opacity=".8"/>
<path d="M50 48 H62" stroke="currentColor" stroke-width="1.2" stroke-dasharray="2 2"/></svg>''',
    "moxon": f'''<svg {_CAB}>
<path d="M30 10 H90 V20 M30 10 V20 M30 50 H90 M30 50 V40 M90 50 V40" stroke="{COBRE}" stroke-width="3"/>
<path d="M54 10 H66" stroke="currentColor" stroke-width="1.2" stroke-dasharray="2 2"/></svg>''',
    "yagi_bibanda": f'''<svg {_CAB}>
<line x1="10" y1="30" x2="110" y2="30" stroke="currentColor" stroke-width="1.6"/>
<line x1="20" y1="6" x2="20" y2="54" stroke="{COBRE}" stroke-width="3"/><line x1="24" y1="14" x2="24" y2="46" stroke="#b44a3a" stroke-width="2.4"/>
<line x1="50" y1="12" x2="50" y2="48" stroke="{COBRE}" stroke-width="3"/><line x1="54" y1="20" x2="54" y2="40" stroke="#b44a3a" stroke-width="2.4"/>
<line x1="74" y1="16" x2="74" y2="44" stroke="{COBRE}" stroke-width="3"/><line x1="84" y1="21" x2="84" y2="39" stroke="#b44a3a" stroke-width="2.4"/>
<line x1="98" y1="23" x2="98" y2="37" stroke="#b44a3a" stroke-width="2.4"/></svg>''',
    "torniquete": f'''<svg {_CAB}>
<line x1="14" y1="30" x2="106" y2="30" stroke="{COBRE}" stroke-width="3"/>
<line x1="60" y1="6" x2="60" y2="54" stroke="{COBRE}" stroke-width="3" opacity=".6"/>
<circle cx="60" cy="30" r="5" stroke="currentColor" stroke-width="1.3" fill="none"/>
<path d="M65 30 Q80 14 90 14" stroke="currentColor" stroke-width="1.2" stroke-dasharray="3 3"/></svg>''',
    "batwing": f'''<svg {_CAB}>
<path d="M54 30 L14 12 M54 30 L14 30 M54 30 L14 48 M14 12 V48" stroke="{COBRE}" stroke-width="2.6"/>
<path d="M66 30 L106 12 M66 30 L106 30 M66 30 L106 48 M106 12 V48" stroke="{COBRE}" stroke-width="2.6"/>
<rect x="54" y="26" width="12" height="8" rx="1.5" stroke="currentColor" stroke-width="1.3"/></svg>''',
    "efhw": f'''<svg {_CAB}>
<line x1="6" y1="52" x2="114" y2="52" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="22" y1="52" x2="22" y2="16" stroke="currentColor" stroke-width="1.6"/><line x1="106" y1="52" x2="106" y2="16" stroke="currentColor" stroke-width="1.6"/>
<line x1="22" y1="20" x2="106" y2="20" stroke="{COBRE}" stroke-width="3"/><line x1="22" y1="20" x2="12" y2="20" stroke="{COBRE}" stroke-width="2"/>
<rect x="16" y="22" width="12" height="8" rx="1.5" stroke="currentColor" stroke-width="1.3"/>
<path d="M22 30 V48" stroke="currentColor" stroke-width="1.4" stroke-dasharray="3 2"/></svg>''',
    "dipolo_hf": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="60" y1="54" x2="60" y2="26" stroke="currentColor" stroke-width="1.6"/>
<line x1="10" y1="22" x2="110" y2="22" stroke="{COBRE}" stroke-width="3"/><rect x="55" y="18" width="10" height="8" rx="1.5" stroke="currentColor" stroke-width="1.3"/></svg>''',
    "vertical_hf": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="60" y1="46" x2="60" y2="8" stroke="{COBRE}" stroke-width="3"/>
<path d="M60 46 L16 46 M60 46 L104 46 M60 46 L30 52 M60 46 L90 52" stroke="{COBRE}" stroke-width="2"/>
<rect x="56" y="43" width="8" height="6" rx="1.5" stroke="currentColor" stroke-width="1.3"/></svg>''',
    "vinv_hf": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="60" y1="54" x2="60" y2="10" stroke="currentColor" stroke-width="1.6"/>
<path d="M60 12 L16 40 M60 12 L104 40" stroke="{COBRE}" stroke-width="3"/></svg>''',
    "abanico": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="60" y1="54" x2="60" y2="26" stroke="currentColor" stroke-width="1.6"/>
<line x1="8" y1="18" x2="112" y2="18" stroke="{COBRE}" stroke-width="2.6"/><line x1="26" y1="24" x2="94" y2="24" stroke="{COBRE}" stroke-width="2.6"/>
<line x1="40" y1="30" x2="80" y2="30" stroke="{COBRE}" stroke-width="2.6"/></svg>''',
    "trampas": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="60" y1="54" x2="60" y2="28" stroke="currentColor" stroke-width="1.6"/>
<line x1="10" y1="22" x2="110" y2="22" stroke="{COBRE}" stroke-width="3"/>
<rect x="30" y="17" width="8" height="10" rx="1.5" stroke="currentColor" stroke-width="1.4" fill="none"/><rect x="82" y="17" width="8" height="10" rx="1.5" stroke="currentColor" stroke-width="1.4" fill="none"/></svg>''',
    "g5rv": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="8" y1="14" x2="112" y2="14" stroke="{COBRE}" stroke-width="3"/>
<path d="M59 15 V46 M61 15 V46" stroke="{COBRE}" stroke-width="1.4"/><rect x="54" y="46" width="12" height="6" rx="1.5" stroke="currentColor" stroke-width="1.3" fill="none"/></svg>''',
    "cantenna": f'''<svg {_CAB}>
<rect x="30" y="14" width="64" height="32" rx="2" stroke="{COBRE}" stroke-width="2.6" fill="none"/>
<line x1="30" y1="14" x2="30" y2="46" stroke="{COBRE}" stroke-width="5"/>
<ellipse cx="94" cy="30" rx="6" ry="16" stroke="{COBRE}" stroke-width="2" fill="none"/>
<line x1="48" y1="14" x2="48" y2="26" stroke="currentColor" stroke-width="1.6"/><circle cx="48" cy="12" r="3" stroke="currentColor" stroke-width="1.3" fill="none"/>
<path d="M104 22 L114 18 M104 30 L116 30 M104 38 L114 42" stroke="currentColor" stroke-width="1.2" stroke-dasharray="3 2"/></svg>''',
    "biconica": f'''<svg {_CAB}>
<path d="M60 30 L36 6 M60 30 L84 6 M60 30 L48 6 M60 30 L72 6" stroke="{COBRE}" stroke-width="2.4"/>
<path d="M60 30 L36 54 M60 30 L84 54 M60 30 L48 54 M60 30 L72 54" stroke="{COBRE}" stroke-width="2.4"/>
<circle cx="60" cy="30" r="2.2" stroke="currentColor" stroke-width="1.3"/></svg>''',
    "slim_jim": f'''<svg {_CAB}>
<path d="M12 12 H108" stroke="{COBRE}" stroke-width="3"/><path d="M12 12 V34 H56" stroke="{COBRE}" stroke-width="3"/>
<path d="M12 34 H56 M70 34 H108 M108 12 V34" stroke="{COBRE}" stroke-width="3"/>
<circle cx="24" cy="12" r="1.8" stroke="currentColor" stroke-width="1.2"/><circle cx="24" cy="34" r="1.8" stroke="currentColor" stroke-width="1.2"/>
<line x1="24" y1="36" x2="24" y2="56" stroke="currentColor" stroke-width="2.6"/></svg>''',
    "helice": f'''<svg {_CAB}>
<ellipse cx="60" cy="52" rx="38" ry="5" stroke="currentColor" stroke-width="1.2" fill="none"/>
<path d="M44 48 Q60 52 76 44 Q60 40 44 40 Q60 44 76 36 Q60 32 44 32 Q60 36 76 28 Q60 24 44 24 Q60 28 76 20 Q60 16 44 16" stroke="{COBRE}" stroke-width="2.6"/></svg>''',
    "windom": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="44" y1="54" x2="44" y2="26" stroke="currentColor" stroke-width="1.6"/>
<line x1="8" y1="22" x2="112" y2="22" stroke="{COBRE}" stroke-width="3"/><rect x="39" y="18" width="10" height="8" rx="1.5" stroke="currentColor" stroke-width="1.3"/></svg>''',
    "l_invertida": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<path d="M30 54 V14 H100" stroke="{COBRE}" stroke-width="3"/><path d="M30 54 L8 54 M30 54 L52 54" stroke="{COBRE}" stroke-width="1.8"/></svg>''',
    "vertical_t": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<path d="M60 54 V14 M24 14 H96" stroke="{COBRE}" stroke-width="3"/><rect x="55" y="38" width="10" height="7" rx="1.5" stroke="currentColor" stroke-width="1.3"/></svg>''',
    "vertical_top_hat": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<path d="M60 54 V14 M20 18 L60 12 L100 18 M30 22 L60 12 L90 22" stroke="{COBRE}" stroke-width="2.4"/><rect x="55" y="38" width="10" height="7" rx="1.5" stroke="currentColor" stroke-width="1.3"/></svg>''',
    "vertical_acortada": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<path d="M60 54 V20" stroke="{COBRE}" stroke-width="3"/><path d="M52 44 H68 M52 40 H68 M52 36 H68" stroke="currentColor" stroke-width="1.6"/></svg>''',
    "dipolo_cargado": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="60" y1="54" x2="60" y2="26" stroke="currentColor" stroke-width="1.6"/>
<line x1="14" y1="22" x2="106" y2="22" stroke="{COBRE}" stroke-width="3"/>
<path d="M32 22 q3 -7 6 0 q3 -7 6 0 M76 22 q3 -7 6 0 q3 -7 6 0" stroke="currentColor" stroke-width="1.5"/></svg>''',
    "vinv_cargada": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="60" y1="54" x2="60" y2="10" stroke="currentColor" stroke-width="1.6"/>
<path d="M60 12 L16 40 M60 12 L104 40" stroke="{COBRE}" stroke-width="3"/>
<path d="M36 26 q3 -6 6 0 q3 -6 6 0 M72 26 q3 -6 6 0 q3 -6 6 0" stroke="currentColor" stroke-width="1.5"/></svg>''',
    "loop_hf": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<path d="M30 36 L82 36 L98 20 L46 20 Z" stroke="{COBRE}" stroke-width="3" fill="none"/>
<line x1="56" y1="36" x2="56" y2="54" stroke="currentColor" stroke-width="1.4"/></svg>''',
    "plegado_hf": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="60" y1="54" x2="60" y2="30" stroke="currentColor" stroke-width="1.6"/>
<path d="M12 20 H108 V28 H12 Z" stroke="{COBRE}" stroke-width="3" fill="none"/><rect x="55" y="25" width="10" height="8" rx="1.5" stroke="currentColor" stroke-width="1.3"/></svg>''',
    "delta_hf": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<path d="M28 46 L92 46 L60 8 Z" stroke="{COBRE}" stroke-width="3" fill="none"/>
<rect x="24" y="42" width="8" height="8" rx="1.5" stroke="currentColor" stroke-width="1.3"/></svg>''',
    "yagi_hf": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="16" y1="30" x2="104" y2="30" stroke="currentColor" stroke-width="1.6"/>
<line x1="16" y1="30" x2="16" y2="30" stroke="currentColor"/>
<path d="M30 14 V46 M58 18 V42 M86 22 V38" stroke="{COBRE}" stroke-width="3.2"/>
<path d="M96 30 H110 M106 26 L110 30 L106 34" stroke="currentColor" stroke-width="1.3"/></svg>''',
    "qfh": f'''<svg {_CAB}>
<path d="M44 10 H76 M44 48 H76" stroke="{COBRE}" stroke-width="2.4"/>
<path d="M44 10 C44 24 76 34 76 48 M76 10 C76 24 44 34 44 48" stroke="{COBRE}" stroke-width="2.6" fill="none"/>
<path d="M60 10 V6 M56 6 L60 2 L64 6" stroke="currentColor" stroke-width="1.3"/></svg>''',
    "romboidal": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<path d="M12 36 L60 14 L108 36 L60 58 Z" stroke="{COBRE}" stroke-width="2.6" fill="none"/>
<rect x="104" y="32" width="8" height="8" rx="1.5" stroke="currentColor" stroke-width="1.3"/></svg>''',
    "bucle_cuadro": f'''<svg {_CAB}>
<line x1="6" y1="56" x2="114" y2="56" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<rect x="34" y="12" width="48" height="40" stroke="{COBRE}" stroke-width="2.6" fill="none"/><rect x="40" y="18" width="36" height="28" stroke="{COBRE}" stroke-width="2.2" fill="none"/>
<rect x="46" y="24" width="24" height="16" stroke="{COBRE}" stroke-width="1.8" fill="none"/>
<path d="M90 24 V38 M95 24 V38" stroke="currentColor" stroke-width="1.6"/></svg>''',
    "efhw_trampa": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="14" y1="54" x2="14" y2="22" stroke="currentColor" stroke-width="1.6"/>
<line x1="14" y1="22" x2="106" y2="22" stroke="{COBRE}" stroke-width="3"/>
<rect x="10" y="22" width="9" height="9" rx="1.5" stroke="currentColor" stroke-width="1.3"/>
<path d="M60 22 m-4 0 a4 6 0 1 1 8 0 a4 6 0 1 1 -8 0" stroke="currentColor" stroke-width="1.5" fill="none"/></svg>''',
    "beverage": f'''<svg {_CAB}>
<line x1="6" y1="54" x2="114" y2="54" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<path d="M14 54 V20 H106 V54" stroke="{COBRE}" stroke-width="2.6"/><rect x="101" y="38" width="10" height="7" rx="1.5" stroke="currentColor" stroke-width="1.3"/>
<path d="M30 14 L10 14 M14 10 L10 14 L14 18" stroke="currentColor" stroke-width="1.3"/></svg>''',
    "bucle_magnetico": f'''<svg {_CAB}>
<rect x="34" y="8" width="52" height="44" rx="3" stroke="{COBRE}" stroke-width="3"/>
<path d="M54 8 H66" stroke="currentColor" stroke-width="5"/><path d="M52 4 H68" stroke="currentColor" stroke-width="1.4"/></svg>''',
}
