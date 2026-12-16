# DESARROLLO — FotosCompare

> Se carga solo en cada chat (lo importa `CLAUDE.md`). Corto y solo lo vigente.
> Historial: `CHANGELOG.md`. Arquitectura, Takeout desde Drive, Picker y pruebas: `DESARROLLO-TECNICO.md` (leer solo la sección del tema).

## 1. Ficha rápida
| Campo | Valor |
|---|---|
| App | FotosCompare |
| Repo | luchorcompartidos/fotoscompare |
| URL publicada | https://luchorcompartidos.github.io/fotoscompare/ |
| Tipo | Web HTML instalable (PWA: `index.html` + `sw.js` + `manifest.webmanifest` + `iconos/`, sin dependencias) |
| Estado | Prototipo |
| Última versión (Release) | v0.2.5 — 2026-12-16 |
| Se conecta con | Google Fotos (Picker), Google Drive (`drive.file`), Takeout, otra carpeta o índice `.json` de otro equipo |
| Dispositivos viejos (Android 5/6) | No aplica (sin APK) |
| Guías del repo home que aplican | ESTANDAR-VERSIONES.md; de GUIA-TECNICA.md, solo la sección del tema |

## 2. Etapa actual
**Takeout desde Drive — Parte 2** (la Parte 1 salió en v0.1.1).
- Objetivo: completar y probar la lectura de los .zip de Takeout directamente desde Drive.

## 3. Pendientes (en orden: el primero es la próxima tarea)
1. Prueba del usuario de v0.2.0 a v0.2.5 — listo cuando: (a) con la app abierta, al salir una Release nueva aparece el aviso, y al abrirla después carga sola la última; (b) con fotos del Picker contra una carpeta de la PC, "✋ Confirmar a mano" (de a una y en bloque) deja marcarlas y apartarlas, y "Deshacer" las devuelve; (c) al elegir PC o Celular y escribir la ubicación, cada sección (resultados, Por carpeta, confirmar a mano, apartar, CSV) muestra de qué equipo y carpeta es cada archivo; (d) v0.2.3: carpeta contra carpeta en la PC (una de respaldo en 🗂️) aparta solo del lado «Dispositivo», con carpetas superpuestas queda bloqueado, y un índice exportado con 📤 desde el celular o la PC se importa en el otro equipo y compara bien; (e) v0.2.4: menú ⋯ → 📲 Instalar la app la instala en la PC y en el celular, abre en su ventana, sin conexión abre igual, y al salir una Release nueva la instalada se actualiza; (f) v0.2.5: en los resultados, «Ordenar por» tamaño, nombre, ubicación y fecha ordena bien en los dos sentidos (y en las parejas, según el lado elegido), y «📋 Copiar ubicación» pegado en el Explorador abre la carpeta del archivo (de los dos lados), y «👁 Abrir» lo muestra.
2. Takeout desde Drive, Parte 2 — listo cuando: todo lo de abajo está hecho y probado:
   - Prueba completa en Chrome headless con `google.picker` y Drive simulados (`page.route`), como la del Picker de Fotos.
   - Renovar el token de Drive (dura 1 hora) sin volver a elegir los .zip (`getDriveToken` con `prompt: ""` desde un clic), y probarlo.
   - Índice guardado de un Takeout de Drive: guardar `id`, `name` y `size` de cada .zip para reconectar sin volver a elegirlos.
   - README: sección "Takeout desde Drive".
   - Velocidad con Takeouts grandes: si es lento, agrupar `.json` cercanos en un solo tramo.
   - Probar contra Google real cuando el usuario tenga la clave de API.
3. Comparación visual de videos.
- Limitaciones conocidas:
  - La comparación visual no cubre HEIC ni RAW (el navegador no los decodifica) ni videos.
  - En el celular (web) no se pueden mover archivos: solo se revisa y se exporta el CSV (para apartar haría falta la APK).
  - Takeout no exporta la "Carpeta bloqueada".
  - Un índice guardado de Takeout no tiene los archivos: para la huella y las miniaturas hay que volver a cargar los .zip.
  - El Picker y Drive no se probaron contra Google real (tampoco las miniaturas grandes del Picker en "Confirmar a mano").
  - El navegador no puede abrir el Explorador de archivos: solo se copia la ubicación para pegarla.
  - El navegador no da la ruta completa de la carpeta elegida: la ubicación la escribe el usuario (si no, se muestra solo desde la carpeta elegida).
  - La confirmación a mano no se guarda con el índice: al recargar la página hay que volver a confirmar.
  - Un índice importado de otro equipo no tiene los archivos: sin miniaturas, y la huella solo si se exportó con huellas.
  - Si la carpeta de respaldo se eligió con «Elegir archivos» (sin acceso a la carpeta), lo superpuesto se detecta por nombre, tamaño y fecha de modificación.

## 4. Decisiones vigentes (no cambiar sin consultar)
- **Nunca borrar.** La app solo identifica, marca y "aparta": mueve los archivos a `_para_borrar` dentro de la carpeta elegida, con registro CSV y "Deshacer". Nada de "Liberar espacio" como el de Google Fotos.
- **Nada viene preseleccionado.** Para marcar en bloque: "Marcar los visibles", con confirmación.
- **Solo copias exactas son marcables:** mismo tamaño más nombre o fecha (Exacto o Idéntico), o huella SHA-256 verificada. Fuerte y Visual y Probable quedan bloqueadas; si la nube pesa menos (recompresión), también. Opciones del usuario: cuentas que valen como respaldo, carpetas protegidas y "Exigir huella".
- **Fotos del Picker (sin tamaño): confirmación a mano** (v0.2.1, pedido del usuario). Única excepción a "solo copias exactas": el usuario las ve lado a lado y las confirma, de a una o en bloque (hasta 300, con exclusión por pareja y dos casillas). Nunca entran en "Marcar los visibles"; al apartar se pide una casilla extra y el registro CSV anota `Confirmación = manual`. Carpetas protegidas y cuentas no elegidas siguen bloqueando.
- **De dónde es cada archivo** (v0.2.2, pedido del usuario): cada fuente del dispositivo tiene equipo (PC o Celular), carpeta elegida y una ubicación opcional que escribe el usuario; todas las secciones que muestran archivos del dispositivo indican equipo y carpeta completa.
- **Respaldo en otra carpeta o en otro equipo** (v0.2.3, pedido del usuario): el lado respaldo acepta, además de Google, una carpeta de este equipo o un índice `.json` exportado desde otro equipo. El respaldo nunca se toca: solo se aparta del lado «Dispositivo», con las mismas reglas de copia exacta. Lo que es el mismo archivo en los dos lados (carpetas superpuestas) queda bloqueado.
- **Web instalable (PWA)** (v0.2.4, pedido del usuario): `sw.js` de `plantilla/sw.js` del repo home (caché `fotoscompare-`, registrado como `sw.js?v=<app-version>`, todo lo propio primero de la red; Google y GitHub fuera del service worker). Menú ⋯ → «📲 Instalar la app» (usa el aviso del navegador si lo da; si no, explica cómo). Se prueba con `pruebas/prueba-pwa.py`.
- **Ordenar y ubicar cada archivo** (v0.2.5, pedido del usuario): «Ordenar por» tamaño, nombre, ubicación o fecha, descendente o ascendente (sin dato, al final; en parejas, según dispositivo o respaldo; se guarda en `localStorage` `fc-orden`; no aplica a «Por carpeta»). Un navegador no puede abrir el Explorador: el usuario eligió el botón «📋 Copiar ubicación» (carpeta con la ubicación escrita por él; del respaldo de Google, cuenta y ruta) más «👁 Abrir» (pestaña con el archivo). Se prueba con `pruebas/prueba-orden.py`.
- **No le interesa "Recuperar lo que falta"**: el objetivo es liberar espacio físico con control.
- **Takeout desde Drive con permiso acotado** (`drive.file` + selector de Google): la app solo ve los .zip que el usuario elige. No usar el permiso de todo Drive.
- **Releases:** por defecto Patch, salvo que el usuario indique otro tipo para el chat (v0.2.0 salió Minor por pedido suyo). Se le puede sugerir Minor o Major, pero sin aplicarlo sin su respuesta.

## 5. Datos técnicos de esta app
- Archivos principales: `index.html` (es la fuente de verdad: estilos + interfaz, `<script>` del núcleo `FC`, `<script>` de la app, el bloque de versión y el registro del service worker); `sw.js` (no se toca en cada versión), `manifest.webmanifest`, `iconos/`. Detalle en `DESARROLLO-TECNICO.md`.
- Cómo se publica: push a main → GitHub Pages; `release.yml` crea la Release.
- Cómo se prueba: Chrome headless (Playwright) servido con `python3 -m http.server` (OPFS e IndexedDB no andan en `file://`); ver «Cómo se construye y se prueba» en `DESARROLLO-TECNICO.md`.
- **Antes de cada push con Release:** poner en `<meta name="app-version">` el número que va a salir (el flujo no lo cambia; si queda viejo, la app muestra siempre el aviso de versión nueva y no se puede recargar a la última).
- Releases: según `ESTANDAR-VERSIONES.md` del repo home (`[major]` / `[minor]` / `[patch]` / `[skip release]` en el commit).
