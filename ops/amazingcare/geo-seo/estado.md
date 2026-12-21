# AmazingCare · OS GEO-SEO (SEO, GEO/IA, blog, Search Console, Merchant)

## Estado actual
- **Command del área (21-oct):** [GEO/SEO OS · Command](https://claude.ai/artifact/CzrFV5p38h6jZwyctchVmM) con las dos marcas, sobre los datasets de `ops/geo-seo/command/`. El dashboard viejo "AmazingCare · OS GEO/SEO" (BJq7vAVShgbSBKiVoucpot) queda congelado.
- **21-oct:** los cambios de blogs del 20-oct quedaron como filas de la tabla del CHANGELOG. Ahrefs y Semrush salieron de `os-data.json` (stack del 19-oct); F07 y F08 usan Search Console por navegador y la herramienta GEO.
- **Accesos probados el 19-oct (solo lectura):** Shopify ✅ · Google Drive ✅ · Ahrefs ❌ "Insufficient plan" · Semrush ❌ sin unidades de API · Search Console, GA4 y Merchant sin conector.
**Último dato leído: Search Console del 1-jul-2025 al 10-sep-2026 (export del 11-sep) y GA4 de jun–sep 2026.**
- **SEO total (GSC, ~12 meses):** 299.351 impresiones (+87% contra enero), 5.837 clics, posición media 6,0.
  - Septiembre parcial (al 10-sep): 15.509 impresiones (−19%), 244 clics y posición 6,88.
  - **La marca convierte:** 78% de los clics en posición 1,3 y CTR 7%, con solo el 22% de las impresiones. "amazing care electrolitos" tiene CTR 10%.
  - **Lo genérico es el potencial:** "electrolitos" suma 69.670 impresiones en posición 6,3, con CTR 0,49%.
- **Blogs (~91K impresiones):**
  - En página 1 baja o página 2: Magnesio (22,5K impresiones, posición 8,1), Electrolitos: qué son (12,8K, posición 10,5) y Creatina (6,8K, posición 11,6).
  - El de más clics es Disautonomía. También rankean bariátrica y electrolitos para running.
  - Los firman nutricionistas colegiadas (E-E-A-T). Los artículos recientes traen schema JSON-LD y FAQPage; los de 2025 probablemente no.
  - Cadencia: 6 publicados en agosto (meta 4 al mes).
- **Fichas de producto orgánicas:** 208.505 impresiones en posición 5,66.
- **Merchant free listings:** casi apagados. 578 impresiones y 29 clics en 12 meses (aunque con posición 3,6 y CTR 5%, el mejor del sitio). En agosto: 13 sesiones (`product_sync`). El grueso de Shopping es pagado (PMax).
- **Orgánico en Shopify (sesiones):**

| Mar | Abr | May | Jun | Jul | Ago |
|---|---|---|---|---|---|
| 2.389 | 2.603 | 4.546 | 1.430 | 1.067 | 1.875 (+76%) |

  - Agosto: 1.875 sesiones → 78 ventas → CVR 4,16% → ~$3,6M estimados. El blog es ~4% del orgánico.
- **GEO / IA (GA4, jun–sep):**
  - ChatGPT: 72 sesiones, 75% nuevos, engagement 52,8% y **3 compras** (Mix 5 sticks y Maracuyá 30 en septiembre). Es el 88% del tráfico de IA. Gemini: 8.
  - Aterriza en fichas de producto y en la página de ciencia/certificaciones, no en el blog.
  - Tendencia: may 14 → jun 14 → jul 12 → ago 22 → sep 24 (en 14 días).
- **Señales GEO:** autoría ✅ · schema ✅ · FAQ parcial · Wikidata y `llms.txt` pendientes · AggregateRating sin verificar · AI Citation Score sin línea base.

## Blogs de diciembre (17-dic)
- Los 3 de noviembre (cafeína entrenar, cafeína concentración, verano) están **publicados desde el 19-nov**.
- 2 nuevos de Antonia subidos **ocultos** para aprobación: `creatina-electrolitos-por-que-combinar` (635898560808) y `creatina-electrolitos-deportes-resistencia` (635898626344). Notion en *Revisión (Oculto)*.
- **21-dic: PUBLICADOS por el usuario** (Notion en Publicado). Falta indexarlos en Search Console y la referencia Wesołowski.
- **21-dic: los 2 quedaron completos** (portada + fotos, imágenes con ambos sabores). Ruta que funcionó: `notion-get-file-content` (guarda la imagen local, máx. 5 MB) → repo `assets/blog-dic/` → `fileCreate` desde raw.githubusercontent. Faltan el OK de Antonia y la referencia Wesołowski.
- "Energy en 1 stick" sigue vacía en Notion. El armador de blogs quedó en `herramientas/blog_builder.py`.

## Métricas al 19-nov (Shopify)
- Orgánico: nov 1.747 visitas al día 19 (ritmo ~2.750, igual a oct) y 52 compras (3,0%, oct 8% por Cyber).
- Blog: 382 visitas en nov (ritmo ~600, récord) y 0 compras directas. Los 5 más leídos (isotónica, disautonomía, migraña, creatina mujeres, sodio) tuvieron 239 visitas en 30 días y no generaron compras.
- IA: 15 visitas en nov (43 en oct); 117 desde agosto, 5 compras. ChatGPT es todo el canal.
- Tablero SEO y GEO actualizado el 19-nov: plan de noviembre, cambios y oportunidades.

## Blogs nuevos de Antonia en Notion (revisión 16-nov)
- **19-nov:** los 3 blogs listos y **ocultos** en Shopify, con portada y fotos subidas por Advanz: cafeína antes de entrenar (635431420200), cafeína y concentración (635439251752) y electrolitos y verano (635451998504, nuevo, subido por Antonia el 17-nov). Notion en *Revisión (Oculto)*. La página "Energy en 1 stick" sigue vacía (no cuenta como blog). Falta: OK de Antonia → publicar con OK del usuario → pedir indexación en GSC (sesión con navegador).
- **17-nov:** los 2 con texto se subieron **ocultos** a Shopify (635431420200 y 635439251752) y quedaron en Notion como *Revisión (Oculto)*. Falta que Antonia: confirme los mg de minerales, decida sobre "sin crash" y suba las fotos (o las mande). Después: publicar (con OK) y pedir indexación en Search Console desde una sesión con navegador (Cowork).
Tres filas creadas el 2-nov en la grilla de blogs. Ninguna está lista para publicar.
- **Cafeína y electrolitos antes de entrenar** → Estado *Cambios*. Riesgo medio. Ya tiene título SEO, meta, handle (`cafeina-electrolitos-antes-de-entrenar`) y keywords. Falta:
  - Aclarar que la dosis estudiada (3–6 mg/kg, 210–420 mg a 70 kg) es mayor que los 80 mg del stick.
  - Verificar 500 mg Na / 250 mg K / 60 mg Mg contra la etiqueta.
  - Decir "stick", no "sachet".
  - Agregar el límite EFSA (400 mg/día, 200 mg por toma).
  - Agregar 3 FAQ.
- **Cafeína y concentración** → Estado *Cambios*. Riesgo bajo. Handle `cafeina-concentracion-efectos-cerebro`. Falta:
  - Diferenciarlo del artículo de abril sobre cafeína y enlazar los dos.
  - "Sin crash" no está en la bibliografía.
  - Agregar el dato EFSA y FAQ.
- **Energy: cafeína e hidratación en 1 stick** → Estado *Pendiente*. La página está vacía.
- **Plan para escalarlos:**
  - Armar un cluster Energy con 4 piezas: los 2 nuevos, el artículo de abril sobre cafeína y energy-vs-bebidas-energeticas.
  - Todo el cluster enlaza a la PDP Energy y al Pack Energy Boost.
  - Publicar antes del 25-nov (Black Friday, Energy -35%).
  - Distribuirlo con el correo N04 [Energy] (Email OS) y con los reels de Antonia.
  - Escribir con respuesta directa al inicio + FAQ schema, pensando en GEO.
  - Ojo: la demanda actual es baja (energy-vs: 12 sesiones en 90 días; artículo de abril: 1), así que el tráfico tiene que venir de enlaces internos y del email.
- **Search Console:** no se leyó, porque esta sesión cloud no tiene navegador. Opciones: correrlo desde la app Desktop, o exportar el CSV de Rendimiento (Consultas y Páginas, 3 meses vs 3 meses anteriores).
- Esperando OK: cambiar el link de los bloques de producto de los 6 blogs a los packs. Toca el cuerpo de artículos antiguos, así que va solo con confirmación.

## Tablero SEO y GEO (29-oct)
- **Link:** https://claude.ai/artifact/VNJoyyeG48NcU67u9X1Qj2 (tipo Dashboard). Es la versión nueva del reporte de oct-26, que queda como foto de octubre.
- **Datos en vivo de Shopify:** orgánico, IA, blog, pedidos por búsqueda, entradas y artículos. El resto son copias fijas: Search Console (export del 11-sep), palancas, plan de noviembre, panel de preguntas para IAs y bitácora de cambios.
- **Pestañas:** Resumen, Oportunidades, IA (GEO), Contenidos (cadencia, plan de noviembre y recorrido de un artículo) y Cómo hablamos (entidad, términos, checklist citable).
- **Lectura al 29-oct:**
  - Orgánico: 2.810 visitas en octubre (+31% contra septiembre), con 228 compras (8,1%).
  - IAs: 42 visitas en octubre; 199 en 2026 con 7 compras. Aterrizan en la home y en las fichas, no en el blog.
  - Blog: 333 visitas en octubre y 3 compras en todo 2026.
  - Ritmo: 35 artículos publicados, unos 4 al mes desde marzo.
- **Hallazgo:** la marca aparece como "Amazing Care" y como "AmazingCare", y la autora como "Antonia Quezada" y como "Antonia Quezada Zavala". Se propone unificar; lo decide el founder.
- **Revisar:** la meta de la colección dice "0% azúcar", pero la ficha dice "sin azúcar añadida". Hay que alinearlas.
- [ ] Plan de noviembre: 4 artículos, en espera del OK de Antonia y del founder.
- [ ] Medir el panel de 10 preguntas de compra el 1-nov.
- [ ] El pedido de email de este mismo mensaje se derivó a AC - Email OS (handoff del 29-oct).

## Cierre 26-oct (canal orgánico)
- **Bloques de producto** (marcados `AC-PRODUCTO-INLINE-TOP/MID`, se insertaron sin reemplazar imágenes) en Disautonomía, Migraña, Bariátricos, Bebida isotónica, Creatina y Creatina en mujeres. En Migraña, Isotónica y Creatina en mujeres también se corrigieron placeholders del schema y un link roto.
- **Regla del usuario:** no se vuelve a editar el body de artículos antiguos. Por eso Magnesio quedó sin tocar.
- **Colección Electrolitos:** SEO title y meta nuevos. **Corrección:** antes dije que el FAQ estaba oculto, pero en realidad la colección no tenía ni descripción ni FAQ. Ahora hay texto + FAQ con schema en el tema sin publicar (sección `ac-collection-faq`). La página sigue sin H1 porque el banner está desactivado.
- **4 blogs nuevos de creatina de Antonia publicados:** cómo tomarla, Creapure, formato stick y running. Todos con CTA a la PDP Creapure y con schema.
- **Listado del blog nuevo:** más leídos primero, filtro por tema, buscador y tiempo de lectura. Está armado en el tema sin publicar 191099437352. Vista previa: https://amazingcare.cl/blogs/noticias?preview_theme_id=191099437352. **Lo publica el usuario** (el agente no puede publicar temas). Ojo: si el MAIN cambia antes, conviene copiar los 3 archivos al tema en vivo en vez de publicar la copia.
- **Notion al día:** los 4 de creatina y Quimio con Estado, ID y URL.
- **Pendientes:**
  - [ ] Publicar el tema del blog.
  - [ ] Activar el FAQ de la colección: se activa al publicar el tema 191099437352.
  - [ ] Rebranding: checklist para Javier en `rebranding-seo-javier.md`.
  - [ ] Feed de Merchant (no hay conector).
  - [ ] Relanzar Creatina y electrolitos (los productos siguen en DRAFT).
  - [ ] Export de GSC de octubre para medir.

## Pedidos de Antonia Quezada (WhatsApp) · aplicado el 20-oct
Detalle en CHANGELOG. POTS y Creatina-electrolitos quedaron ocultos y con redirección 301; los dos de Cyber bajaron en el listado; Alergias y Viajes tienen el texto que Antonia corrigió en Notion (en Viajes se quitó el alcohol); el de Quimioterapia está publicado.
- [x] 20-oct: el usuario cargó las fotos internas de Alergias, Viajes y Quimio, y la portada de Quimio. Alergias y Viajes conservan su portada anterior. Los dos de Cyber siguen sin portada.
- [ ] Relanzar "Creatina y electrolitos" con texto de Antonia (borrar antes la redirección 301).
- [x] Blogs de creatina de Antonia: 4 publicados el 26-oct. Quedan como ideas: retención de líquido y menopausia/adultos mayores.
- [x] 26-oct: Notion actualizado (Quimio y creatinas).

## Reporte SEO y Blog oct-26 (21-oct)
- Página: https://claude.ai/artifact/FA4yYDZxaGjfa5Xgs81jwY (fuente: `reportes/2026-10-reporte-seo-blog.html`). La versión en Docs (SzgcEW48SPQNV4ci7ffta1) quedó descartada. Incluye crecimiento, Search Console (export 11-sep), blog, 7 palancas para escalar y qué valida la nutricionista y qué el founder.
- [ ] Pendiente: Planificador de palabras clave de Google Ads y proyecciones, más Search Console de octubre. Hay que sacarlos del navegador del usuario o de una sesión de Claude en su computador.

## Lectura orgánico 20-oct (Shopify, búsqueda sin utm = orgánico)
- Sesiones orgánicas por mes 2026: ene 5.755 · feb 5.090 · mar 1.748 · abr 1.839 · may 3.674 · jun 1.378 · jul 997 · ago 1.854 · sep 2.150 · oct 2.086 (al día 20). Contra oct-25 (2.644 en el mes completo), octubre va a ~3.200 proyectado: +20% interanual.
- Checkouts orgánicos: jul 28 → ago 77 → sep 101 → oct 202 (con el Cyber).
- **Blog orgánico:** mar 19 → jun 54 → ago 132 → sep 268 → oct 150. Crece, pero es ~7% del orgánico y desde marzo ha convertido **1 vez** (2 checkouts en 90 días, ambos desde Disautonomía).
- **La venta orgánica entra por marca:** `/collections/packs` (2.198 sesiones, 167 checkouts), home (1.956 / 166) y `/collections/electrolitos` (1.039 / 48), todo en 90 días.
- Merchant free listings (`product_sync`): 32 sesiones en sep-oct con 15,6% de conversión, la mejor del sitio.
- Blogs estacionales o de nicho casi sin tráfico: Fiestas Patrias 8, Cyber 6, POTS 6, Alergias 14 en 90 días.

## Decisiones tomadas
- **2026-10-19 (usuario): stack GEO/SEO = Notion + Search Console (por navegador/Cowork o export CSV) + Google Ads (Planificador de palabras clave) + una herramienta GEO por definir.** Ahrefs, Semrush y GHL quedan fuera. Ciclo semanal: export de GSC → `gsc_cubos.py` (cubos GANA / CASI / CTR_BAJO / NO_RINDE) → acciones en la grilla de Notion; además, 10 prompts GEO manuales hasta tener la herramienta.
- **19-oct:** el OS publica `os-data.json` con `fuente: "os"`. Respecto de la semilla de Growth: F02 pasa a `en-curso` (relanzar el blog de creatina con Antonia), F04 lo ejecuta geo-seo (depende de cro.F04 para AggregateRating) y se agregan F05 (blogs en página 2), F06 (blogs YMYL sin aprobar), F07 (sin GSC en vivo) y F08 (GEO sin línea base).
- **1-sep:** el reporte SEO excluye PMax (va por el carril pagado y aparece solo como nota). Separa orgánico, Merchant free listing, blog y GEO.
- **No cambiar los titles de artículos** (Patricio: resetea las impresiones). La palanca es el CTR y empujar posiciones.
- **Keywords atadas a producto real:** foco en electrolitos, fibra y Energy. Magnesio no tiene producto. En sep-26 creatina tampoco tenía, pero **desde oct-26 sí existe Creatina Creapure**, así que el blog de creatina (6,8K impresiones) pasa a tener producto detrás (sin confirmar si ya se enlazó).
- **Merchant:** solo free listing, marcado como venta pendiente. En una nota interna figura como no contratado (setup a cotizar).
- **Blogs YMYL:** el autor siempre es el profesional clínico, nunca Advanz. El contenido del cliente se enriquece, no se reescribe (skill `advanz-shopify-blog-publisher`).
- **11-sep:** se construyó `functions/api/gsc.js` (API de Search Console, `webmasters.readonly`, `GSC_SITE_URL=sc-domain:amazingcare.cl`) y se rehízo la pestaña SEO del command center en 3 vistas: SEO general, fichas/Merchant y blogs.
- **14-sep:** se propuso un GEO Scoreboard: auditar 10 prompts de compra en ChatGPT y registrar si aparece Amazing, en qué posición y qué fuentes cita. Crear un segmento fijo "Canal IA" en GA4 y Shopify.

## Pendientes / próximos pasos
- [ ] Subir los 3 blogs de página 2 (Magnesio, Electrolitos qué son, Creatina) al top 5, y enlazar el blog de creatina a la nueva PDP de Creatina.
- [ ] Optimizar el feed de Merchant para ganar free listings (cotizar el setup).
- [ ] Correr la auditoría de los 10 prompts en ChatGPT (necesita Chrome logueado o que el usuario lo haga a mano) y armar el GEO Scoreboard.
- [ ] Schema `Review`/`AggregateRating` en las PDP, Wikidata y `llms.txt`. Reforzar la página de ciencia/certificaciones (COA, composición).
- [ ] Conectar los secrets de GSC en el command center de Cloudflare para tener datos en vivo.
- [ ] Reporte SEO de septiembre y octubre (solo existe el de agosto). Subirlo a Notion en Reportes Mensuales.
- [ ] Listicle de conversión estilo claranovalabs con el contenido del blog de lipedema (pedido el 26-ago, sin entregable).

## Fuentes
- session_01LShHSCJAqKAqsnPedFPhRW: reporte SEO de agosto (https://claude.ai/code/artifact/e978475d-a771-41a1-8250-4985be6c182b) y drafts de las skills `advanz-reporting` y `advanz-seo-geo-engine` (modo F)
- session_01X6TVMKPeTJfuPs56hHBmVw: export de Search Console del 11-sep y pestaña SEO/GEO del command center
- Rama `origin/claude/epic-pasteur-1v818p`: `command-center-cf/functions/api/gsc.js` y `command-center-cf/data/gsc-export/*.csv`
- session_014qJfxPHjDMJgFTkac6jMLo: análisis del canal IA/ChatGPT (14-sep)
- session_01PmvGFUXiETFEMitMuHkvin: blog de lipedema y electrolitos (26-ago; solo se leyó el inicio)
- Artifact de referencia SEO: https://claude.ai/code/artifact/ca6a37d6-0a9c-4f02-812c-3d93d01285c7 (no leído)
