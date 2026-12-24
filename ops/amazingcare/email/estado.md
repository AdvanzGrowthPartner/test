# AmazingCare · OS Email (Klaviyo, CRM, retención)

## Estado actual
**Último dato leído: 24 nov 2026 (Klaviyo y Shopify). Panel único del OS: https://claude.ai/artifact/G4oH1DpezsbDeyfJneiWBx («Panel del Motor de Correo»). Desde el 24-nov reemplaza al Command «Email OS · AmazingCare» (RhKD7ygrYif6epFeNkYgtA), que queda congelado sin borrar. `command/URL` apunta al panel, y en cada cierre se republica con los datos de `os-data.json` · datos en `os-data.json`.**

### 24-dic · Meme navideño y Feliz Navidad
- **Meme navideño** (V2): a la base completa, sin compras de los últimos 14 días. Reprogramado a las 12:02 CL a pedido del usuario. UTM `dic-push-meme-navidad`.
- **Feliz Navidad** (V2): programado a las 18:00 CL, solo a compradores (7.044), con Smart Sending apagado para que no lo salte el envío del mediodía. UTM `dic-navidad-saludo`.
- La imagen de Feliz Navidad dice «el quipo» en vez de «el equipo». El usuario decidió enviarla así.
- En Notion: «Llegaron los días largos» figura como Enviado y «Noticia Energy» como Programado, pero ninguno está en Klaviyo.

### 21-dic · Creatina 25% OFF enviado
- Campaña «AC_DIC04_Creatina_25OFF» (01MACZSAVVB4JACTD8AQ1MH50D) programada para el 21-dic a las 18:37 de Chile.
  - Asunto: «25% OFF en Creatina + Electrolitos 💦». El preview text se edita en la campaña.
  - Contenido: 5 secciones en PNG con UTM `dic-push-creatina-25off`.
  - Audiencia: base completa, sin compras de los últimos 14 días, con Smart Sending.
- Regla: el HTML no lleva preheader escondido; el preview text va solo en el campo de la campaña.
- Pendiente: leer los resultados a las 24 h.

### 17-dic · Revisión de la grilla de diciembre (status, cambios, comentarios)
- **Enviado en diciembre (Klaviyo):** Extensión Black (1-dic, 7 compras, $309 mil), Berries (5-dic, 6, $326 mil), Creatina+Electrolitos (7-dic, 5, $194 mil), Creatina 2do (9-dic, 6, $281 mil). Todos a la base completa (~10.700), con apertura del 24%. **Nada salió entre el 10 y el 17-dic.**
- **Aprobados sin envío:** Electrolitos Problema/Solución (3-dic), Us vs Them (4-dic), Regalo ideal (10-dic, V3 del 10-dic), Creatina 5 g stick (11-dic, V3 del 15-dic).
- **Cambios de la clienta (Frani):**
  - Ya lo probaste: pasó de teaser a «¡Ya disponible! 25% OFF»; asunto y preview de Notion siguen desactualizados.
  - Regalo ideal: la bolsa se agrega al pedido y llega para que ellos la armen; no la armamos nosotros. Hay que corregirlo en todos los bloques.
  - Creatina stick: 6 ajustes, segundo bloque con sandía y bloque tipo marketplace con el descuento de lanzamiento.
  - Meme Energy: el fondo ya no es celeste, va en tonos Energy (4-dic). Está en Cambios y no hay versión nueva.
- **V1 subidas el 10-dic sin respuesta:** No compres, Creatina 25% OFF, Noticia Energy, MEME navideño y Regalos antes del 24. Humor Perdón está «Sin confirmar»; su copy es un teaser de Black y está obsoleto.
- **Sin empezar:** Feliz Navidad (24-dic) y Año Nuevo ×2 (26 y 29-dic, falta la mecánica). Regalos antes del 24 necesita la fecha límite de despacho.

- **17-dic (tarde):** el usuario reordenó la grilla y va a programar los envíos él mismo en Klaviyo.
  - 17-dic: Regalo ideal a las 12:30 y Días largos a las 14:30.
  - 18-dic: Creatina stick a las 12:30 y Meme Energy a las 14:30. Meme Energy sigue en «Cambios».
  - En Klaviyo no había nada programado. El [Follow-up] Black ya estaba cancelado, así que se cierra ese pendiente.
  - Riesgo: dos envíos el mismo día con Smart Sending de 18 h; el segundo se salta a quien ya recibió el primero.

- **Regalo ideal: links y UTM validados por el usuario (17-dic).** Plantilla UJDC5E: PNG original en 5 secciones por color, `utm_campaign=dic-navidad-regalo-ideal` y `utm_content` por sección. Regla de ahora en adelante: subir siempre en PNG original, cortar solo en franjas horizontales en cada cambio de color y usar el formato de UTM de los envíos anteriores.
- **Regalo ideal (V3) quedó en Klaviyo como borrador:** campaña «AC_DIC01_Navidad_Regalo» (01MA2VBXWRN2R4T2QJDFY1WQ2Q), con la misma audiencia que los envíos de diciembre. La programa el usuario. Los cortes de la imagen están en `diciembre/regalo-ideal/`.

### 1-dic · Cierre de Black y grilla de diciembre
- **Black · Último día** (30-nov, 12:09): 10.754 destinatarios, 19,3% de apertura, 14 compras, CLP 669 mil. Esta vez no hubo envíos saltados.
- **Evento extendido hasta el 1-dic 23:59.** El seguimiento «[Follow-up] Push_Black-Último día» quedó programado para el 2-dic a las 12:09, después del cierre. Hay que moverlo o cancelarlo: falta el OK del usuario.
- **Grilla de diciembre:** 10 fichas en Notion (`diciembre/fichas-notion.md`). Ofertas y lanzamientos a la base completa a las 12:30; contenido, intriga y meme solo a activos; saludo de Navidad el 24-dic a las 10:00.

### 30-nov · Horario del último correo de Black
- **Lo que salió en Black 2026:**
  - PreBlack (24-nov): 10.929 destinatarios, sin ventas.
  - «Push_Black-Comenzó» (25-nov): llegó a solo **24 personas**. Smart Sending saltó a 11.034 porque salió 17,75 h después del PreBlack (F15).
  - «Push_Black-Creatina 30%off» (27-nov, 16:27): 10.851 destinatarios, 27 compras, CLP 1,34M, RPR 124.
- **Venta de la tienda del 26 al 29-nov:** CLP 14,0M. La mejor hora fue las 22:00, seguida de las 13:00.
- **Compras atribuidas a email por hora, Black 2026:** el bloque 12–14 h tuvo 18 de 88 y el bloque 21–23 h, 19 de 88.
- **Envíos de evento según la hora de salida:**
  - 12–14 h: conversión 0,51%, RPR 258.
  - 15–18 h: conversión 0,21%, RPR 109.
  - 18:30–21 h: conversión 0,18%, RPR 92.
  - antes de las 12 h: conversión 0,17%, RPR 80.
  - Las aperturas tardan 8–9 h en llegar al 50%.
- **Recomendación:** enviar el último correo a las 12:00–12:30 con Smart Sending apagado, y el reenvío a no abridores a las 20:00.

### 25-nov · PreBlack a 24 h
- Push_PreBlack_1 («Se acabó la espera», 24-nov 16:30, 10.929 destinatarios), leído a 24 horas: abre 19,6%, clic 0,85% (3,5× el promedio de noviembre), 0 ventas, bajas 0,11%, rebote 0,19%. Salió a la misma audiencia de siempre: popup + compradores + SUSCRIPTORES, sin los que compraron en 14 días.
- «Black inició» se está armando; todavía no aparece en Klaviyo.

### 24-nov (tarde) · Panel rehecho con 9 tabs y bases de Black
- **Panel** (misma URL, nombre «Email OS - AmazingCare»). Tabs fijos: Resumen, Eventos (foco Black), Anual, Campañas, Flujos, Entrega, Captura, Base y Retención. Tiene gráficos temporales, la proyección de Black y la comparativa con Black 2025 y los Cyber. El generador quedó en `panel/gen.py`, junto con `head.html`.
- **Lo que confirmó el usuario.** El PreBlack 1, «Se acabó la espera», salió el 24-nov a 10.895 personas (3,1% de apertura en las primeras horas). Hay 2 de 4 correos aprobados. La mecánica es hasta 40% off. Carritos Black se activa, pero falta el diseño. El pop-up no aplica en evento, y en Black no se segmenta porque no hubo precalentamiento.
- **Proyección de Black 2026 (27-nov→1-dic):** piso de CLP 16,9M (igual que en 2025), base de 18,7M (+11%, lo que creció el Cyber de octubre comparando 8 días contra 8) y techo de 20,2M (+20%, lo que creció octubre completo). El escenario de riesgo es 13,5M. El email pesa 32–37% en los eventos.
- **Comparativa de eventos** (venta neta): Black 2025, 16,9M en 5 días; Cyber oct 2026, 21,2M en 7 días; Cyber jun 2026, 23,6M en 6 días; Cyber oct 2025, 17,9M; Flash jul 2026, 6,1M.
- **Qué tienen Recompra 2 y SEC3:** Recompra 2 es la plantilla por defecto de Klaviyo, en inglés. SEC3 es una copia de SEC2, sin botón al checkout y con imágenes sin link. Queda como fuga F12.
- **Reputación:** Klaviyo sugiere excluir al 81,6% de la base, que no interactuó en 30 días (queda como F14). Para el cierre de diciembre van el Plan 1 de Patricio (motivo no comercial: beneficios, sorteos, concursos) y el Plan 2 (adquisición, capitalizar la base en 30 días y limpiar). Nacho confirma que las piezas no comerciales de la grilla (N01–N08) no salieron.
- **Command Center de Black** (amazing-command-center.pages.dev): no se pudo leer desde esta sesión por un error de DNS o de red. Las bases salieron de Shopify y Klaviyo.

### 24-nov · Black: estado y panel único
- **Klaviyo al 24-nov: 0 campañas de Black 2026 creadas** (solo existen las de 2025). El último envío fue el 16-nov, así que van 8 días sin campañas. La grilla N01–N09 no salió: 0 de 9 piezas. Quedan N10 (25), N11 (27) y N12 (30). Nueva fuga: F13.
- **La vara de Black 2025:** semana 27-nov→1-dic con CLP 16,87M y 480 órdenes. Tres correos atribuyeron CLP 6,59M; el Inicio (27-nov) solo, 4,35M con RPR 482. Salieron a 13–15 audiencias apiladas, incluidas MAYORISTAS y Preview List.
- **Noviembre 2026 al 24:** venta neta de CLP 7,42M con 193 órdenes; CLP 1,59M atribuidos a email. Las campañas de noviembre cerraron con 25,2% de apertura (el 16-nov subió a 25,1% al madurar), clic de 0,24% y RPR de 25.
- **Flujos, 30 días:** CLP 469 mil, de los que Carritos AON pone 360 mil. Recompra 2 y SEC3 siguen con 0 clics. Welcome sigue en borrador y Carritos Black no existe.
- **Captura:** el pop-up tuvo 9.784 vistas en septiembre, 33 en octubre y 15 en noviembre; las altas bajaron de 641 a 216 y a 32. El pedido a CRO sigue abierto.
- **Plan propuesto, espera OK:** encender Welcome; Carritos Black clonado de Cyber; borradores de N09/N10 (25), Inicio (27, base sin MAYORISTAS), reenvío a no abridores (28) y Últimas horas (30, engaged + carrito). Mecánica de Black por definir con Frani.

### 16-nov · Cómo venimos en Klaviyo y el problema de entrega
- **30 días (17-oct→16-nov):** CLP 2,63M atribuidos a email (campañas 2,33M, flujos 0,29M). Noviembre al 16: 4 envíos, todos a la base completa (~10,9k), con apertura de 23,3%, clic de 0,22% y RPR de CLP 23, el peor mes del registro. Ninguno es de la grilla N01–N12.
- **Entrega:** la parte técnica está sana: entrega 99,7%, rebote 0,27%, spam 0,009% y bajas 0,15%. El problema es la **bandeja**. La apertura bajó de ~28% en septiembre a 24,6% el 10-nov, aunque la base creció 2,5× (los que abren se estancaron en ~2,6k). En noviembre, las aperturas en Office 365 caen 55% y las de Gmail 18%. En sep y oct, Smart Sending saltó 23,5k envíos (7,9k en Precyber clon del 2-oct y 7,3k en el Concurso del 14-sep). Las semanas del 5-oct y el 9-nov tuvieron 3 envíos por perfil. Entre 74% y 87% de los clics de sep y oct fueron bots. Nuevas fugas: F11 y F12.
- **Flujos:** Welcome sigue en borrador. Carritos AON es el único rentable (CLP 257k; SEC2 con RPR 5.057). Recompra email 2, SEC3 y SEC1 variación tienen 0 clics. Post-compra: 1 venta. Nutrikit «NO USAR» sigue vivo.
- **Propuesto, espera OK:** encender Welcome; revisar los 3 correos sin clics; segmento engaged para envíos de base antes de Black; tope de 2 envíos por semana; Carritos Black desde Carritos Cyber; apagar Nutrikit; revisar DMARC y Postmaster (DNS); sunset en diciembre.

### 05-nov · Flujo de recompra (aviso de AC - GEO/SEO OS, verificado en Klaviyo)
- **Cómo está VNCVuB, solo lectura:** espera 20 días → "Recompra_Email 1 - Dia 20" → espera 15 días → "Winback Email 2 - Dia 45". El segundo correo sale el **día 35**, no el 45 que dice su nombre. El flujo no se toca desde el 18-ago.
- **Propuesta de GEO/SEO al usuario:** cambiar las esperas a 35 y 40 días (correos el día 35 y el 75). Es un cambio manual: el MCP de Klaviyo no edita esperas.
- **Criterio del Email OS:** una espera fija, sea de 20 o de 35 días, no sirve para todos los formatos. A quien compra 30 sticks se le acaba el producto cerca del día 30, así que un primer correo el día 35 llega tarde. Lo correcto es ramificar por formato (A06): Energy 10 → día 8 · 12 sticks → día 10 · 30 sticks → día 25 · Pack Mix 60 → día 50 · Súper Pack 150 → día 130. Si se elige un arreglo rápido sin ramas, que sea 25 y 35 días (cubre el formato más vendido por órdenes, Berries 30) y renombrar el segundo correo como "Día 60". Cualquier cambio necesita OK y se anota en el CHANGELOG.

### 30-oct · Fichas para diseño y peso de los correos
- **Fichas N01–N12 creadas en la grilla de Notion** con Aprobación final = Producción. N04 queda en Sin empezar porque falta la noticia. Links en `noviembre/fichas-notion.md`. Cada ficha tiene la referencia copiada de la página NOVIEMBRE, la composición con copy y las indicaciones para diseño, en 4–5 bloques. La página NOVIEMBRE no se tocó.
- **Peso:** los correos de octubre son 3 cortes PNG de una sola imagen, sin texto vivo, sin alt y con un único link. Pesos: Halloween ~1,86 MB, Valor stick ~0,90 MB y Pack Mix ~0,93 MB. En septiembre hubo cortes de hasta 2,3 MB. El HTML pesa ~15 KB, así que Gmail no recorta: el peso está en las imágenes. Regla nueva: ≤ 800 KB por correo, ≤ 200 KB por imagen, JPG 80% y texto clave en HTML (F10).
- **UTM:** las plantillas traen la UTM tipeada a mano y con errores (utm_campaign=pre-cyber en Valor stick, =haloween en Halloween). F04 se reabre.
- **Artifact Email Noviembre:** se corrigió la fuente "Venta atribuida a email" (el loader no leía la respuesta) y se agregó el enlace al Panel del Motor de Correo (G4oH1DpezsbDeyfJneiWBx), que sigue siendo el diagnóstico del motor.

### Corte 29-oct y plan de noviembre
- **Artifact de trabajo de noviembre:** https://claude.ai/artifact/TyheCMx6pWGUCpiq3c6TEL ("Email Noviembre · AmazingCare"). Es un dashboard con 6 pestañas: resumen de ventas, grilla, flujos con diagramas, campañas, accionables y sistema/claims. Ventas, campañas y flujos se leen en vivo de Shopify y Klaviyo; la grilla, los accionables y las reglas están en `noviembre/*.json`. El Command `command/URL` sigue siendo el tablero del OS.
- **Ventas octubre (Shopify, al 28-oct):** venta total $36,36M, venta neta $29,51M, 777 órdenes, ticket $37.976 y recompra 41,7%. En septiembre: $16,46M y 381 órdenes.
- **Email octubre (Klaviyo, Placed Order por canal):** $9,79M, el 26,9% de la venta total. Sep $3,83M (23,3%) · ago $4,03M · jul $3,19M · jun $5,91M · may $6,34M.
- **Campañas 1–29 oct:** $8,94M y 161 compras en 16 envíos (11 principales + 5 seguimientos), casi todos a base completa (~10.900). Eso pasa el techo de 80.000 destinatarios. Después del Cyber cayó todo: Checklist (26-oct) $26 por destinatario y Creatina AMAZINGWEEN (29-oct) $2 con dato parcial.
- **Flujos en 90 días:** Carritos_AON $1,54M y 27 compras (el que más vende) · Welcome_AON $412K, **en borrador desde el 4-oct** (sep $278K, oct $0) · Postcompra 1 compra en 597 · Recompra_AON 1 compra en 1.026 · Carritos_Cyber en borrador (jun $565K) · Navegación abandonada en borrador, falta la pieza.
- **Top productos en 30 días:** Súper Pack 150 $6,17M · Pack Mix 60 $5,55M · Berries 30 $4,17M (205 órdenes) · Creatina Creapure $2,09M.
- **Lineamientos de noviembre (Notion "NOVIEMBRE"):**
  - 8 correos spot más 4 de Black Friday, del mié 25 a las 10:00 al lun 30 a las 23:59.
  - Descuentos hasta 40% OFF: Electrolitos 30% ($530 el stick), Energy 35% ($780), Fibra 40%, Creatina 30% ($630), Creatina con Electrolitos 30% ($1.399).
  - Envío gratis sobre $50.000. Creatina con Electrolitos disponible desde el 24-nov.
- **Grilla propuesta:** N01–N12 en `noviembre/grilla.json`.
  - Los spot salen a las 14:30, en lunes o jueves, a segmento (Interesados ~3.000 o Compradores ~4.300), con envío gratis como mecanismo.
  - Los de Black salen a las 12:30.
  - Son ~63.900 destinatarios en el mes, bajo el techo de 80.000. La venta proyectada de campañas es ~$6,4M, de la cual ~$5,1M es Black.
  - Las 5 filas viejas de noviembre en la grilla de Notion tienen propuesta de qué hacer en `noviembre/grilla_previa.json`.
- **Estándar (sistematización en Notion, resumido en `noviembre/reglas.json`):**
  - Horarios: evento a las 12:30, contenido y segmento a las 14:30, nunca entre 18:00 y 19:00. Mejores días: jueves y lunes.
  - Frecuencia: 6–8 spot, techo de 80.000 destinatarios y nunca un tercer envío en 7 días al mismo segmento.
  - Reenvío a no-abridores: sí.
  - Asuntos: mecanismo en los primeros 40 caracteres, en mayúsculas.
  - Estructura de 7 módulos, con mecanismo obligatorio.

### Novedades 19–21 oct
- **Seguimiento de Creatina (no-aperturas):** salió el 19-oct a las 10:57 sin que nadie lo frenara. Llegó a 291 destinatarios, 33% abrió y no hubo compras. Ya no hay nada que decidir.
- **Push_Halloween (19-oct, 20:47):** 10.288 entregados, 22% de apertura, 0,21% de clics, 9 compras y $421K ($41 por destinatario).
- **Campañas 1–21 oct:** $8,29M y 151 compras. Octubre suma 9 envíos principales y 5 seguimientos, sobre el techo de 6–8 al mes.
- **Reseñas (handoff de la sesión "Email — Klaviyo-Loox", 21-oct):** Judge.me está activo, pero convierte ~2% (13 reseñas sobre ~690 órdenes en octubre). Faltan tres cosas: acceso a la configuración y stats de Judge.me (o una llamada de 15 min), decidir si se desinstala Loox y activar el flujo de recordatorio de reseñas en Klaviyo. Quedó como fuga F07.

### Cierre email Cyber oct-26 y post-Cyber (leído el 19-oct)
- **Campañas 1–19 oct:** $7,87M y 142 compras. Durante el Cyber (1–11 oct) fueron $7,45M y 137 compras, con ~$136 por destinatario.
- **Mejor envío:** "Cyber_Valor stick_Correo" (5 oct), con 10.679 entregados, 50 compras y $2,57M ($241 por destinatario).
- **"¡COMENZÓ!" corregido:** desde el 3 oct los envíos a base completa llegan a 10,5–10,9K perfiles. La base es SUSCRIPTORES + Amazing_Todos los compradores + Captura_Welcome_Popup 10%, y excluye Amazing_Compras_14d.
- **Post-Cyber:** PackMix_Push (14-oct) rindió $35 por destinatario y Creatina_5 cosas (17-oct) $6. Los clics bajaron a 0,07–0,10%: hay fatiga. El seguimiento de Creatina a no-aperturas estaba programado para el 19-oct a las 10:57.
- **Flujos 1–19 oct:** el de carrito trajo 13 compras y $735K, pero su primer correo (5 min) tuvo 0 compras. Post-compra y Recompra_AON tuvieron 0 compras.
- **Pop-up:** 18 vistas y 12 envíos entre el 28 sep y el 18 oct. Sigue casi sin mostrarse.
- **UTM:** las 13 campañas de octubre tienen `add_tracking_params` activo. Faltan los flujos y validar en GA4.

### Histórico (dato al 4 oct)
- **Base:** ~10,8–11K perfiles en Klaviyo. Conversión atribuida con Placed Order `RP5iQ9`, ventana de 5 días.
- **Envíos Cyber oct-26:**

| Correo | Envío (hora Chile) | Entregados | Apertura | Clics | Compras | Venta atribuida |
|---|---|---|---|---|---|---|
| Pre-Cyber "Prepara tu carrito" | 1 oct 21:31 | 7.858 | 26,4% | 0,9% | 17 | $1,09M |
| "¡COMENZÓ! Hasta 40% OFF" | 2 oct 12:17 | 3.037 (solo 28% de la base) | 20,5% | 1,3% | 7 | $422K |
| "¡NUEVA! Creatina Creapure" | 3 oct 20:37 | 10.825 | 9,9% (dato parcial) | 0,2% | 2 | $125K |

  - Total: 26 compras y $1,64M. Un correo a base completa rinde ~$139 por destinatario (~$1,25M netos si llega a toda la base).
  - El flujo de carrito en el evento aportó 2 compras por $109K (51 destinatarios). El día 1 había enviado 13 correos sin compras.
  - Seguimiento programado: "¡Creatina AmazingCare ahora formato stick!", lunes 5 oct 20:37, a no-aperturas.
- **Agosto-26:** campañas $2,83M y flujos $554K (snapshot del command center, se excluyen las etiquetas NO USAR/Nutrikit).
- **Julio-26:** 11 envíos → $3,34M, con apertura de 26,4%. Fue el peor mes del año en apertura.
- **Sep 1–14:** email $200K y 26 órdenes (reporte quincenal).
- **Captura:** en el CyberDay jun-26 el pop-up de Klaviyo casi no se mostró (0–6 vistas al día contra 1.000–2.400 sesiones diarias). El gap de recuperación de carrito en eventos se estimó en $600–750K "dejados en la mesa".
- **Patrón operativo:** las campañas se crean y envían el mismo día. En ago-26 no había nada programado con anticipación (Scheduled = 0).

## Decisiones tomadas
- **20-ago (Fiestas Patrias):**
  - Código **CELEBRACONAMAZING** al 25% en todo el catálogo, **solo por cupón** (no automático). El código va grande en las piezas comerciales.
  - En los educativos el código va en el bloque de cierre, no en el hero.
  - Se adapta lo ya aprobado sumando la "capa 18 sept"; no se rehace.
  - Calendario FP: Pack Mix (sáb 23) · "Se Adelantó el 18" (lun 24, 25% + código en el hero) · Mundo Bio Jumbo (jue 27, 20% en retail del 25-ago al 22-sep, **fuera del cupón**) · Bajón 3PM (28) · 5 Momentos (4-sep) · Manchas Blancas (6-sep, "últimos días").
  - Amazing Contigo y Concurso son iniciativas, no piezas de oferta.
- **Regla del cliente (Frani, 20-ago):** el código de descuento y el envío gratis van en piezas distintas, en paralelo. El pop-up FP lleva el Pack Mix.
- **Asuntos:** el % va dentro de los primeros 40 caracteres y la mecánica en mayúsculas.
- **Techo de frecuencia:** 6–8 envíos spot por mes. Agosto quedó en 11 por el adelanto de FP (no se sacó ninguno porque no hubo instrucción).
- **Oct-26:** no se envía nada sin confirmación. Las recomendaciones quedan como borrador.

## Pendientes / próximos pasos
- [x] **Cierre email del Cyber oct-26:** hecho el 19-oct (ver arriba).
- [x] (Resuelto: desde el 3-oct se envía a base completa.) Recomendación del 4-oct: reenviar "¡COMENZÓ!" al ~72% que no lo recibió (envío inteligente apagado o asunto distinto), más un envío a base completa el lunes 5 (CyberMonday) y otro el miércoles 7 ("últimas horas"). No hay confirmación de que se haya ejecutado.
- [ ] Arreglar la visibilidad del pop-up de captura y la recuperación de carrito antes del próximo evento. Se evaluó sumar recuperación por WhatsApp.
- [ ] **UTMs:** las campañas ya los llevan. Faltan los flujos y validar en GA4 (F04).
- [ ] **Post-Cyber:** bajar la frecuencia a base completa y segmentar por enganche (F05). Requiere OK.
- [ ] **Flujos de post-compra y recompra sin compras:** revisar timing, oferta y CTA (F06).
- [ ] **Reseñas (F07):** acceso a Judge.me, decidir sobre Loox y activar el flujo de recordatorio en Klaviyo. Requiere OK.
- [ ] **Antes de Black (todo requiere OK; detalle en la pestaña Accionables del artifact):**
  - [ ] A01 · Encender Welcome_AON (F08).
  - [ ] A02 · Armar Carritos_Black desde Carritos_Cyber (F09).
  - [ ] A03 · Cargar N01–N12 en la grilla de Notion.
  - [ ] A04 · Pop-up de captura.
  - [ ] A05 · Cerrar con Frani la mecánica de Black y la noticia de N04.
  - [ ] A06 · Recompra por formato.
  - [ ] A07 · Escalera del carrito.
  - [ ] A08 · Post-compra y pedido de reseña.
  - [ ] A10 · Audiencias de la semana Black.
  - [ ] A11 · Dominio y UTM en plantillas.
- [ ] Mantener `os-data.json` y el Command al día en cada cierre (contrato del Command Center).
- [ ] Pendientes FP que quedaron abiertos: fecha de activación y bases del concurso (el correo del 1-sep estaba mal calendarizado), y copy y propuesta del Plan Amazing Contigo. Validar si se cerraron (sin confirmar).
- [ ] Huincha "18 sept" en los flujos: el cliente la dejó en radar para planificar cambios masivos con más tiempo en la próxima campaña.

## Fuentes
- session_01MLGvNVcyGZBjw1Ey4x8HPU: Klaviyo Cyber oct-26 (war room https://claude.ai/artifact/4NHYGwnx1PFnXEVMp12b7S, pestaña Status/Stock)
- session_01X7qEXaRtGv6z36odTW5a3t: campaña Fiestas Patrias, grilla de correos y comentarios en Notion (20-ago)
- session_01X6TVMKPeTJfuPs56hHBmVw: Reporting Master (reporte de email de agosto embebido en el command center)
- session_01BVePuAZzyGKWnTLxrwckRG: reporte semanal (códigos, CARRITO10)
- Notion: Grilla de correos, Lineamientos AGOSTO, Lineamientos anuales 2026
