# FotosCompare 🖼️

Compara las fotos y videos de un **dispositivo** (PC con Windows o celular Android) contra un **respaldo**: **Google Fotos** (la nube), otra carpeta del mismo equipo o el índice de otro equipo. Muestra qué está solo en la nube, qué está solo en el dispositivo, qué está en los dos y qué hay que revisar.

**App:** https://luchorcompartidos.github.io/fotoscompare/

Todo se procesa en el navegador: no se sube nada a ningún servidor.

## Ordenar y ubicar cada archivo (v0.2.5)

En los resultados: **Ordenar por** tamaño, nombre de archivo, ubicación (carpeta) o fecha, en orden descendente o ascendente (en las parejas, según el dispositivo o según el respaldo). La elección queda guardada. Cada archivo, de los dos lados, tiene **📋 Copiar ubicación** y, si está cargado, **👁 Abrir** (lo muestra en otra pestaña). Ningún navegador deja que una web abra el Explorador de archivos: se copia la carpeta y se pega en la barra del Explorador (Ctrl+L, pegar, Enter). Para que la ruta sea completa, escribí la ubicación al agregar la carpeta (por ejemplo `D:\Fotos`).

## Instalar la app (v0.2.4)

Menú ⋯ → **📲 Instalar la app** (o el ícono de instalar de Chrome/Edge; en el celular, Chrome ⋮ → *Agregar a la pantalla principal*). Queda con su ícono y abre en su propia ventana. Es la misma web: se actualiza sola con cada versión, conserva lo guardado y abre sin conexión (para comparar contra Google hace falta internet).

## Fuentes de la nube

Se pueden sumar varias cuentas y combinar las dos formas:

- **📦 Takeout (biblioteca completa):** se eligen todas las partes `.zip` del export de [takeout.google.com](https://takeout.google.com) (solo "Google Fotos"), o la carpeta descomprimida.
  - Los `.zip` se leen sin descomprimirlos, con un lector propio que soporta ZIP64 (archivos de más de 4 GB).
  - De cada foto toma el nombre original, la fecha de captura y la URL de los `.json` del Takeout. Contempla `.supplemental-metadata.json`, los nombres recortados, los duplicados `(1)` y las copias editadas.
  - La misma foto repetida en la carpeta del año y en los álbumes se cuenta una sola vez, con sus álbumes.
- **🔑 Conectar la cuenta (Google Photos Picker API):** se abre Google Fotos, se eligen hasta 2000 fotos o videos y se compara en vivo.
  - Desde marzo de 2025 Google no permite que otras apps lean la biblioteca completa. Por eso el Takeout sigue siendo la única forma de comparar todo.
  - Las fotos elegidas no traen tamaño, así que su mejor nivel posible es "Fuerte".

### Configuración inicial del Picker (una sola vez)

Usa el ID de cliente web del proyecto de Google Cloud de `multigdrive`. Se puede cambiar en **⋯ → Configurar acceso a Google**. En ese proyecto:

1. **APIs y servicios → Biblioteca:** habilitar **Google Photos Picker API**.
2. **Credenciales → cliente web → Orígenes de JavaScript autorizados:** agregar `https://luchorcompartidos.github.io`.
3. **Pantalla de consentimiento / Acceso a los datos:** agregar el permiso `https://www.googleapis.com/auth/photospicker.mediaitems.readonly`. En modo prueba, la cuenta tiene que estar en **Usuarios de prueba**.

## Respaldo en otra carpeta o en otro equipo (v0.2.3)

En la tarjeta del respaldo, **🗂️ Otra carpeta o el índice de otro equipo**:
- **Otra carpeta del mismo equipo** (un disco externo, una copia): "Elegir carpeta" o "Elegir archivos", con equipo, nombre y ubicación opcional.
- **Otro equipo:** en el equipo A se agrega la carpeta del lado «Dispositivo» y con **📤** se exporta su índice (`.json` con nombre, tamaño, fechas y carpeta de cada archivo, sin las fotos). Opcionalmente con huellas byte a byte (SHA-256) y huellas visuales. En el equipo B se abre con **📥 Importar índice de otro equipo**.

Reglas:
- El respaldo **nunca se toca**: solo se aparta del lado «Dispositivo» y solo lo que tiene una copia exacta en el respaldo (mismas reglas de siempre).
- Si las carpetas se superponen (una dentro de la otra, o la misma), los archivos que son el mismo en los dos lados quedan **bloqueados**, y al apartar se controla que nada de lo que se mueve sea el respaldo de otro archivo marcado.
- Con un índice sin huellas, las coincidencias no exactas no se pueden verificar; con huellas, sí.
- Un índice de más de 14 días muestra un aviso.

## Fuentes del dispositivo

- **PC:** "Elegir carpeta".
- **Celular:** "Elegir archivos" (abre la galería).
- **De dónde es cada archivo (v0.2.2):** se elige si es la PC o el celular y, opcionalmente, se escribe la ubicación (por ejemplo `D:\Fotos`), porque el navegador solo informa el nombre de la carpeta elegida. En las fuentes, en "Se compara: …", en cada archivo de los resultados, en "Por carpeta", al confirmar a mano, al apartar, en "Apartados", en el historial y en los CSV (columna "Carpeta") se indica el equipo, la carpeta elegida y la carpeta completa de cada archivo.

De cada archivo se lee:
- la fecha EXIF y las dimensiones (JPEG, PNG, HEIC/HEIF y AVIF);
- la fecha y las dimensiones de los videos (MP4, MOV, 3GP);
- si no hay fecha interna, la que figura en el nombre (`IMG_20231105_143000`, `PXL_…`, `Screenshot_…`, `WhatsApp Image … at …`);
- como último recurso, la fecha del archivo, que es menos confiable.

## Niveles de coincidencia

| Nivel | Criterio |
|---|---|
| Exacto | mismo nombre y mismo tamaño |
| Idéntico (otro nombre) | mismo tamaño y misma fecha y hora |
| Fuerte | mismo nombre (o la misma foto con otra extensión) y misma fecha y hora, o mismo nombre y mismas dimensiones |
| Visual (misma imagen) | se ve igual según la huella visual (después de usar 🧠) |
| Probable | coinciden algunos datos, pero falta alguno para confirmar |
| Dudoso | mismo nombre con fecha distinta, o misma hora con otro nombre |

Opciones:
- **Tolerancia de hora:** de 1 s a 1 min.
- **Otro huso horario:** acepta diferencias exactas de media hora, hasta 14 h.
- **Contar "Probable" como coincidencia.**

Otras funciones:
- **🔎 Verificar huella:** compara con SHA-256 el archivo local y el del Takeout.
- **🧠 Coincidencias visuales (v0.0.2):** analiza las fotos que quedaron sin pareja o dudosas con una huella visual (dHash de 64 bits). Encuentra la misma foto aunque Google la haya recomprimido, esté renombrada o no tenga fecha.
  - Usa la miniatura interna del JPEG cuando existe, con la orientación EXIF y el recorte de las barras negras. Si no hay miniatura, decodifica la imagen reducida.
  - Sensibilidad: estricta (4), normal (8) o amplia (12) bits de diferencia. Si las fechas no coinciden para nada, la pareja queda como Dudosa.
  - No cubre HEIC ni RAW (el navegador no los puede mostrar) ni videos.
- **🧬 Duplicados (v0.0.2):** grupos de copias dentro del dispositivo y dentro de la nube (por ejemplo, entre cuentas).
  - Son idénticos si coincide el tamaño y además el nombre o la fecha y hora; después de 🧠 también se suman los visuales.
  - Muestra cuánto espacio se liberaría y se exporta a CSV.
- **CSV:** exporta la pestaña actual o el resultado completo.
- **Miniaturas, filtros y búsqueda.**

## Revisar respaldos (v0.1.0)

Sirve para decidir **con control** qué hacer con lo que ya está en la nube. La app **nunca borra**:

- **Nada viene marcado.** Se marca archivo por archivo, o "los visibles" del filtro actual, con confirmación.
- **Solo se pueden marcar las copias exactas:** mismo tamaño y mismo nombre o fecha, o huella SHA-256 verificada.
  - Si la copia de la nube pesa menos (recomprimida por "Ahorro de espacio"), queda bloqueado.
  - También quedan bloqueadas las coincidencias Fuerte, Visual o Probable.
- **✋ Fotos elegidas en vivo (Picker):** no traen tamaño, así que la app no puede comprobarlas. Si al verlas lado a lado son la misma foto, las podés **confirmar a mano**: de a una ("✋ Confirmar a mano") o en bloque ("✋ Confirmar a mano los visibles…", hasta 300, excluyendo las dudosas y con dos confirmaciones). Quedan marcadas como "Confirmada a mano"; "Marcar los visibles" no las toma. Al apartar se pide una confirmación más y el registro las anota como `manual`. Lo más seguro sigue siendo un Takeout con "Verificar huella".
- **🛡️ Reglas de seguridad:** qué cuentas valen como respaldo, carpetas protegidas y "Exigir huella verificada".
- **Avisos:** si el Takeout tiene más de 14 días o no se sabe su fecha.
- **📦 Apartar** (PC con Chrome o Edge y carpeta elegida con "Elegir carpeta"): mueve los marcados a `_para_borrar` dentro de esa carpeta, manteniendo la estructura, y deja un `registro-….csv`. Con **⋯ → Apartados → Deshacer** vuelven a su lugar.
- **Celular (web):** se revisa y se exporta el CSV.

## Por carpeta (v0.1.0)

Árbol de carpetas del dispositivo con lo que tiene copia exacta, copia no exacta o ningún respaldo. Muestra archivos, peso y porcentaje, y permite revisar o proteger cada carpeta.

## Guardado e historial (v0.1.0)

- Los índices (no las fotos) se guardan en el navegador (IndexedDB), así que se pueden volver a usar sin leer los .zip.
- Las carpetas de la PC se reconectan y solo se releen los archivos que cambiaron. También se guardan las huellas visuales.
- **⋯ → Historial** muestra cada comparación con sus totales.

## Próximas versiones (ideas)

- Coincidencia visual para videos (por fotogramas).
- Recuperar a una carpeta de la PC lo que está solo en la nube.
- Leer el Takeout desde Google Drive con el núcleo de multigdrive.
- APK y .exe.

Notas técnicas para seguir el desarrollo: [`DESARROLLO.md`](DESARROLLO.md).

## Versiones

Sigue el estándar de la caja de apps (`luchorcompartidos/home` → `ESTANDAR-VERSIONES.md`):

- El número va en `<meta name="app-version">`.
- El tipo de Release se indica en el commit con `[major]`, `[minor]`, `[patch]` o `[skip release]`.

**GitHub Pages:** *Settings → Pages* → **Deploy from a branch → main → / (root)**.
