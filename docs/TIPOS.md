# Tipos de antena en detalle

Qué hay simulado de cada tipo y qué trae su plano. El resumen, con dibujos, está en el [README](../README.md#tipos-de-antena).
Nada se ha medido todavía.

| Tipo | Estado | Plano |
|---|---|---|
| Dipolo de media onda | **Simulado** (validado contra la teoría, sin medir) | 1 hoja A4: vista general, lista de corte, ROE simulada, detalle del centro a 1:1 |
| J-pole de alambre | **Simulado** (sin medir) | 2 hojas A4: resumen y detalle 1:1 del fondo de la U, el adaptador y la toma |
| Dipolo de manga de coaxial | **Simulado** (modelo de banda estrecha, sin medir) | 1 hoja A4 y el **patrón del extremo del cable a 1:1**: tramos, lista de corte, ROE simulada y pelado; cable y VF en el cajetín |
| Colineal CoCo (2–8 tramos de coaxial) | **Simulado, sin validar frente a un caso publicado** ni medido | 2 hojas A4 más el **patrón del coaxial a 1:1** (tramo y punta, con los pelados, en A4 apaisadas con solape): tramos sin escala con su longitud física y eléctrica, red en L y detalle 1:1 de la unión cruzada |
| J-pole de Koch | **Simulado** (sin medir; la J-pole recta tampoco) | Resumen y plantilla del alambre a 1:1: una hoja, **A3** o **mosaico de A4** con solape, marcas de registro y mapa de montaje |
| Discone (8 o 16 varillas) | **Simulado** (sin medir ni validar frente a un caso publicado) | 1 hoja A4: cotas, lista de corte, ROE y plantilla 1:1 de la pieza central y del ángulo del cono |
| Cantenna (lata como guía de onda con una sonda, de 433 MHz a 2,4 GHz; la lata real manda) | **Simulado** con la lata como malla de hilos (la ganancia y la impedancia cambian ~0,5 dB y ~10 Ω con la malla), **sin medir ni validar frente a un caso publicado** | 1 hoja A4: lata con cotas, piezas, ROE, aviso si la lata no pasa la frecuencia o es corta, y plantilla 1:1 del taladro del conector (N, SMA o SO-239, cotas orientativas) |
| Ground plane (radiador λ/4 y 4 radiales a 45°) | **Simulado** en espacio libre, sin medir | 1 hoja A4: cotas, lista de corte, ROE y plantilla 1:1 de la brida del conector (SO-239 o N, cotas orientativas) y del ángulo de los radiales |
| Dipolo en V invertida | **Simulado** en espacio libre, sin medir | 1 hoja A4: cotas, lista de corte, ROE y vértice a 1:1 con el ángulo |
| Yagi de 3 a 15 elementos (dipolo plegado, eje de plástico o metal) | **Simulado**, sin medir ni validar frente a un caso publicado; la corrección del eje metálico sale de la bibliografía, no del modelo | 1 hoja A4 (más una de elementos y eje si hay más de 3 o eje metálico): elementos y separaciones, lista de corte, ROE y el centro del plegado a 1:1 |
| Bicónica | **Simulado**, sin medir ni validar frente a un caso publicado | 1 hoja A4: cotas, lista de corte, ROE y pieza central a 1:1 |
| Torniquete en X (dipolos cruzados) | **Simulado** (razón axial 0 dB en el cénit, en espacio libre), sin medir | 1 hoja A4: vista, lista de corte (brazos y línea de 75 Ω), ROE y centro del cruce a 1:1 |
| Dipolo de HF | **Simulado** sobre suelo real (εr y σ típicos, sin medir en tu terreno), sin medir | 2 hojas A4: la antena con ROE por banda y el balun o choke 1:1 con su comprobación con el NanoVNA |
| V invertida de HF | **Simulado** sobre suelo real, sin medir | igual que el dipolo de HF |
| Dipolo en abanico multibanda (2 a 5 bandas) | **Simulado** sobre suelo real, sin medir; los hilos se acoplan, hay que ajustar en la antena | 2 hojas A4 |
| Dipolo de dos bandas con trampas | **Simulado** con trampas ideales (Q = 100), sin medir; la trampa real hay que ajustarla | 3 hojas A4: antena, balun y bobina y condensador de la trampa |
| G5RV con escalerilla | **Simulado**, sin medir; con línea ideal; no adapta sola en todas las bandas (se usa con acoplador) | 2 hojas A4 |
| Vertical de HF con 8 radiales elevados | **Simulado** sobre suelo real, sin medir; ROE ≈ 1,1 a 7,1 MHz con R ≈ 45 Ω, pero la ganancia sale ≈ 0 dBi por las pérdidas del suelo | 1 hoja A4 |
| EFHW de HF con transformador 49:1, 64:1 o 9:1 | **Simulado** sobre suelo real con transformador ideal, sin medir; los datos del transformador real son de montajes de aficionados, sin verificar | 3 hojas A4: la antena con la ROE por banda, el transformador (núcleo, vueltas, condensador y dibujo a 1:1) y su ajuste con carga de prueba y NanoVNA |
| Colineal con bobinas de fase (2 a 6 secciones) | **Simulado** en espacio libre con bobinas ideales, sin medir; la bobina real hay que medirla y ajustarla | 2 hojas A4: vista, lista de corte y ROE simulada; y la bobina de fase a 1:1 con su medida y ajuste con el NanoVNA |
| Colineal bibanda 145 / 433 MHz (2 o 4 secciones) | **Simulado** en espacio libre con componentes ideales, sin medir; banda estrecha en 145 MHz | 2 hojas A4: antena con la ROE de las dos bandas, y el enlace bobina + condensador en serie a 1:1 con su medida y ajuste con el NanoVNA |
| Yagi bibanda 145 / 433 MHz | **Simulado** en espacio libre (dos dipolos desde el mismo punto, un solo coaxial; ROE ≈ 1,0 y 6,3 dBi hacia delante en las dos bandas), sin medir; los dos dipolos se acoplan y la banda baja es sensible al largo (2 % = ROE 1,3) | 1 hoja A4: vista, lista de corte, posiciones en el eje y la ROE de cada banda |
| Moxon rectangular | **Simulado** en espacio libre (ROE ≈ 1,0 sin adaptador, 6,6 dBi hacia delante, delante/detrás ≈ 15 dB), sin medir ni validar frente a un caso publicado | 1 hoja A4: vista con cotas, lista de corte (con las puntas dobladas), ROE y ganancia |
| Quad cúbica de 2 elementos | **Simulado** en espacio libre (ROE ≈ 1,0 sin adaptador, 8,4 dBi hacia delante, delante/detrás ≈ 10 dB), sin medir ni validar frente a un caso publicado | 1 hoja A4: vistas frontal y lateral con cotas, lista de corte, ROE y ganancia |
| Cuatro dipolos apilados en fase | **Simulado** en espacio libre con líneas ideales (75 Ω iguales; ROE ≈ 1,0, 9,6 dBi hacia los dos lados), sin medir; las pérdidas reales del coaxial restan ganancia | 1 hoja A4: vista de frente con las líneas de fase, lista de corte, ROE y ganancia |
| Delta loop | **Simulado** en espacio libre (ROE ≈ 1,0 sin adaptador, ≈ 4 dBi hacia los dos lados del plano del lazo), sin medir ni validar frente a un caso publicado | 1 hoja A4: vista de frente con cotas, lista de corte, ROE y sensibilidad al perímetro |
| Halo | **Simulado** en espacio libre con un transformador λ/4 ideal de 25 Ω (dos coaxiales de 50 Ω en paralelo; ROE ≈ 1,0, ≈ 1,2 dBi, omnidireccional con polarización horizontal), sin medir ni validar frente a un caso publicado | 1 hoja A4: vista desde arriba, lista de corte, ROE y sensibilidad al radio |
| Dos Yagis de 5 elementos apiladas | **Simulado** en espacio libre con líneas ideales de 75 Ω iguales (ROE ≈ 1,0, 12,2 dBi hacia delante, delante/detrás ≈ 10 dB), sin medir | 2 hojas A4: vista lateral con las líneas de fase y lista de corte, y los elementos de cada Yagi |
| Batwing (dipolo de alas) | **Simulado**, sin medir ni validar frente a un caso publicado | 1 hoja A4: vista, lista de corte (radios y borde), ROE y abanico a 1:1 |
| Slim Jim | **Simulado** en espacio libre (ROE ≈ 1,0 sin adaptador, 2,7 dBi), sin medir ni validar frente a un caso publicado | 2 hojas A4: resumen con lista de corte y ROE, y detalle 1:1 de la U y la toma |
| Hélice axial | **Simulado** en espacio libre con plano de malla (9 dBi, razón axial ≈ 1 dB; adaptador de λ/4 ideal), sin medir ni validar | 1 hoja A4: vista, lista de corte, Z, adaptador, ganancia y ROE |
| Windom / OCFD (HF) | **Simulado** sobre suelo real con transformador 4:1 ideal, sin medir | 2 hojas A4: antena y ROE por banda (40/20/10 m), y el transformador 4:1 |
| L invertida / vertical con T, top hat o bobina (160 m a 2200 m) | **Simulado** sobre suelo real con radiales y bobina de Q 200, sin medir; la pérdida del suelo de NEC2 en LF es optimista | 2 hojas A4: vista, lista de corte, bobina y red en L, eficiencia según radiales |
| V invertida cargada / EFHW de dos bandas con trampa / lazo de onda completa / dipolo plegado / delta loop (HF) | **Simulado** sobre suelo real con bobinas, trampa y transformadores ideales, sin medir | 2 a 4 hojas A4: vista, lista de corte, ROE por banda, balun o transformador y trampa |
| Yagi de HF (2 o 3 elementos) / rómbica terminada | **Simulado** sobre suelo real (sin boom, mástil ni terminación real), sin medir | 1 hoja A4: vista desde arriba, lista de corte, ganancia y delante/detrás |
| QFH (hélice cuadrifilar) | **Simulado** en espacio libre con línea de fase ideal, sin medir ni validar | 1 hoja A4: vista, lista de corte, ROE y razón axial |
| Bucle de cuadro de recepción | **Simulado** sobre suelo real, de recepción, sin medir | 1 hoja A4: vista, lista de corte, L, C, Q y altura efectiva |
| Dipolo cargado (160 m) | **Simulado** sobre suelo real con bobinas de Q 200, sin medir | 1 hoja A4: vista, lista de corte, bobinas, ROE |
| Beverage (recepción) | **Simulado** sobre suelo real, de recepción, sin medir | 1 hoja A4: vista, piezas, delante/detrás |
| Bucle magnético pequeño | **Simulado**, sin medir; el condensador y sus pérdidas mandan | 1 hoja A4: vista, tubo, condensador, Q, eficiencia |

## Ganancia teórica

Ganancia máxima simulada (NEC2) del diseño de cada tipo, que sale también en el cajetín de los planos y en la galería de la web
(`wire/ganancias.json`). Es **de referencia**: espacio libre en VHF/UHF, suelo normal a 10 m en HF, sin mástil ni entorno. Si el diseño trae su
propia simulación, el cajetín da esa.

| Tipo | dBi |
|---|---|
| Dipolo, J-pole, V invertida, ground plane, manga, torniquete | 1,8 a 2,4 |
| Discone, bicónica, batwing | 1,4 / 2,9 / 4,4 |
| Cantenna (lata de 0,6 a 0,75 λ de diámetro, 0,75 λg de largo) | 6,9 (6,8 a 7,1 según la malla) |
| Colineal con bobinas de fase, 2 / 3 / 4 / 5 / 6 secciones | 3,3 / 4,8 / 5,5 / 6,2 / 6,7 |
| Colineal bibanda (145 / 433 MHz), 2 y 4 secciones | 2,2 / 3,9 y 3,2 / 4,7 |
| Yagi bibanda (145 / 433 MHz) | 6,2 / 6,3 |
| Moxon rectangular | 6,6 |
| Slim Jim / hélice axial (6 vueltas) / Windom de HF | 2,7 / 9,0 / 6,0 |
| L invertida 160 m / vertical con sombrero 630 m / dipolo cargado 160 m | 1,0 / −0,2 / 2,1 (eficiencia 41 / 31 / 25 %) |
| Beverage 160 m / bucle magnético 1 m en 80 m | −11,5 / −13,1 |
| V invertida cargada 160 m / EFHW con trampa 40–30 m / lazo de onda completa 40 m | 1,3 / 5,7 / 6,7 |
| Dipolo plegado 40 m / delta loop 40 m | 6,0 / 1,1 |
| Yagi de HF de 3 el. 20 m / rómbica 20 m / QFH 137 MHz | 11,9 / 14,0 / 4,1 |
| Quad cúbica de 2 elementos | 8,4 |
| Cuatro dipolos apilados en fase | 9,6 |
| Delta loop | 4,1 |
| Halo | 1,2 |
| Dos Yagis de 5 elementos apiladas | 12,2 |
| CoCo de coaxial (4 tramos) | 6,2 |
| Yagi, 3 / 5 / 7 / 10 / 15 elementos | 8,7 / 10,2 / 11,7 / 12,2 / 13,2 |
| HF sobre suelo (dipolo, EFHW, G5RV, trampas, V invertida) | 5,2 a 6,4 |
| Vertical de HF con radiales elevados | 0,0 |
