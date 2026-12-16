# FotosCompare · Datos técnicos

> Se consulta por sección, solo la del tema que se va a tocar (lo indica `CLAUDE.md`).

## Arquitectura

Un solo `index.html`, sin dependencias. Se arma desde tres fuentes con un script (ver "Cómo se construye"):

1. **head.html:** estilos (tema claro y oscuro con `data-tema`) y el HTML de la interfaz.
2. **core.js:** objeto `FC`, sin interfaz, que también se puede probar en Node:
   - `zipEntries`/`zipBlob`: lector de ZIP propio. Lee el directorio central y ZIP64, y descomprime con `DecompressionStream("deflate-raw")`.
   - `readTakeout`: une cada foto con su `.json` (`supplemental-metadata` y sus versiones recortadas, `(n)`, `-editado`, live photos) y unifica las copias de álbum.
   - `localMeta`: JPEG (EXIF, orientación, miniatura EXIF, SOF), PNG, HEIF/AVIF (`iinf`/`iloc`/`ipma`/`ispe`/`irot` + Exif) y MP4/MOV (`mvhd`, `tkhd`). `dateFromName` saca la fecha del nombre.
   - `compare`: índices por nombre, nombre base, tamaño y segundo de captura. Niveles en `LV`/`LV_TXT`; categorías `ambos`, `solo` y `dudoso`.
   - `vhash`: dHash de 64 bits sobre la miniatura EXIF (recortada a la proporción real) o la imagen reducida, con un margen de 48 para las zonas lisas y descarte de imágenes planas. También `visPairs` y `hamming`.
   - `dupes`: union-find por tamaño más nombre o fecha, por nombre más fecha (cuando no hay tamaño) y por pares visuales.
3. **app.js:** la interfaz.
   - Fuentes: Takeout, Picker y local. La carpeta local usa File System Access si existe; si no, `webkitdirectory`.
   - Compara y arma las filas (`buildRows`, `applyVisual`), con pestañas, miniaturas y CSV.
   - Revisar respaldos: `estado()` (estados `ok`, `ver`, `blk`, `apa`, y para el Picker `conf`/`man` con `l._manual`), `marcable()`, selección, `confirmarUna()`/`confirmarVarios()` (vistas con `urlVista()`), `apartar()` y `verApartados()`. "Por carpeta" con `carpetas()`.
   - Respaldo que no es de Google (v0.2.3): fuentes en `S.cloud` con `kind: "local"` y `lado: "c"` (carpeta, vía `addLocal(list, {side: "c"})`) o `kind: "indice"` (importado). Sus archivos tienen `src: "local"` y `_dev`, igual que los del dispositivo; `srcDe()`/`apartar()` solo miran `S.local`, así que nunca se mueven. `W()` da los textos («la nube» o «el respaldo»).
   - Mismo archivo en los dos lados: `mismoArchivo()` (con `isSameEntry` si hay handles) y `mismoSync()` (nombre + tamaño + `mtime`, solo si el respaldo es de este equipo: carpeta o índice con `devId` = `DEV_ID`). `marcarMismos()` corre tras comparar; `apartar()` vuelve a controlar contra todos los respaldos marcados del mismo tamaño.
   - Índice exportado: `{app: "FotosCompare", tipo: "indice", v: 1, devId, fecha, acc, equipo, carpeta, ubic, items}` (`limpio()` + `sha` en hexadecimal opcional, sin miniatura EXIF). La huella usa `huellaDe(c)`: `c.sha`, `c.blob` o `c.ent`.
   - IndexedDB `fotoscompare` v2, con los stores `fuentes`, `historial`, `apartados` y `raices`.
4. **Bloque de versión:** `plantilla/version-bloque.html` del repo home, tal cual (`LOG_FN` vacío), desde v0.2.0.

**Detalle importante:** los accesos a carpetas (`FileSystemDirectoryHandle`) se guardan aparte, en `raices`, y **solo se leen al reconectar o deshacer**. Así, si un navegador falla al leerlos, la app igual abre. Leer de IndexedDB un handle de OPFS cuelga el Chrome headless de pruebas; con carpetas reales no debería pasar, pero quedó aislado igual.

**Takeout desde Drive:**
- `FC.driveFile(meta, token, fetch?)` imita un Blob: `size`, `slice(a, b).arrayBuffer()` y `read(a, b)` con encabezado `Range` sobre `files/{id}?alt=media`. Cuenta `bytes` y `pedidos`. Reintenta en errores de red, 429 y 5xx; con 401 avisa que el acceso venció.
- `zipEntries` funciona igual sobre ese objeto. `zipBlob` detecta `zip.remote` y usa `zipBlobRemote`: un solo pedido con encabezado local más datos (estima el largo con `nlen`/`xlen` del directorio central).
- En la app: `loadPicker` (`apis.google.com/js/api.js` → `gapi.load("picker")`), `getDriveToken` (token aparte con `drive.file`), `elegirEnDrive` (DocsView de .zip con carpetas, multiselección, `setAppId` = número de proyecto, el prefijo del ID de cliente) y `driveMeta` (`files.get` con `size`). `leerZips(files, acc, how)` es común a los .zip locales y de Drive.
- Requiere en Google Cloud: **Google Picker API** habilitada, una **clave de API** (restringida al sitio y a Picker API) cargada en el menú → "Configurar acceso a Google" (`cfg.apiKey`), y el permiso `drive.file` en la pantalla de consentimiento. Drive API ya está habilitada por multigdrive. **No se probó contra Google real.**
- El núcleo de `multigdrive` es Dart (Flutter), así que no se reutiliza código: solo el cliente OAuth y el proyecto.

**Picker:**
- Cliente OAuth web del proyecto de `multigdrive` (`414410842048-ac53…`), con Google Identity Services (token en ventana emergente).
- Permisos `photospicker.mediaitems.readonly` y `userinfo.email`. El pedido de `maxItemCount` es 2000.
- Las miniaturas y la huella visual usan `baseUrl` con el encabezado Authorization; **no se probó contra Google real** si lo permite (CORS).

## Cómo se construye y se prueba

Las fuentes de trabajo no están en el repo: el `index.html` publicado es la fuente de verdad. Para editar:
- Separá las partes (`<script>` del núcleo, `<script>` de la app) o editá el `index.html` directo.
- Mantené `core.js` sin referencias a la interfaz.

Pruebas que se usaron, con Chrome headless (Playwright) y archivos generados con Python (PIL y ffmpeg):
- **Takeout de ejemplo:** `.json` con `supplemental-metadata`, nombres recortados, `(1)`, `-editado`, la misma foto en un álbum y una versión ZIP64.
- **Carpeta local:** EXIF con huso horario, foto girada (orientación 6) con miniatura con barras, un video MP4 y un HEIC sintético.
- **Picker:** respuestas simuladas con `page.route` y un objeto `google.accounts.oauth2` falso.
- **Confirmar a mano (v0.2.1):** Picker simulado (`page.route` para sessions, mediaItems y `baseUrl` con CORS) + carpeta en OPFS: una por una, en bloque con exclusión, "Quitar confirmación", casilla extra al apartar y registro con `manual`.
- **De dónde es cada archivo (v0.2.2):** fuente con `equipo`, `carpeta` y `ubic` (se guardan con el índice); `ligar()` pone `it._dev` en cada archivo; `carpetaDe()`, `raizTxt()` y `eqDe()` arman los textos. Prueba: Takeout .zip + carpeta en OPFS con ubicación `D:\Fotos` + "Elegir archivos" como celular.
- **Carpeta contra carpeta e índice (v0.2.3):** OPFS con `resp/` y `rev/` (mismo nombre y tamaño, uno con contenido distinto), `showDirectoryPicker` simulado con una cola de rutas: verificación de huellas, apartar solo del dispositivo, exportar con huellas (`expect_download`) e importar con `set_input_files`; carpetas superpuestas (la misma, y una subcarpeta como respaldo) quedan bloqueadas y no se aparta el respaldo.
- **Apartar y deshacer:** sobre OPFS, reemplazando `window.showDirectoryPicker` por `navigator.storage.getDirectory()`. Servir con `python3 -m http.server`, porque OPFS e IndexedDB no funcionan en `file://`.
