# FotosCompare · CHANGELOG

> Lo más nuevo arriba. El detalle de cada versión está también en las Releases de GitHub.

- **v0.2.5** (2026-12-16): resultados ordenables (tamaño, nombre, ubicación, fecha; descendente o ascendente; en parejas por dispositivo o respaldo; se recuerda) y, por archivo, «📋 Copiar ubicación» y «👁 Abrir»; prueba `pruebas/prueba-orden.py`.
- **v0.2.4** (2026-12-16): web instalable (PWA): `manifest.webmanifest`, íconos (con versión `maskable`), `sw.js` de la plantilla del repo home (abre sin conexión y se actualiza con cada Release), menú ⋯ → «📲 Instalar la app» y ayuda; prueba `pruebas/prueba-pwa.py`.
- **v0.2.3** (2026-12-16): número de versión del HTML corregido a v0.2.3 (había quedado en v0.2.1 y el aviso de versión nueva no se iba); respaldo en otra carpeta del mismo equipo o en otro equipo (📤 exportar índice `.json` con huellas opcionales, 📥 importarlo); bloqueo de carpetas superpuestas; textos «la nube» / «el respaldo» según el caso; arreglado el botón «Elegir archivos» del dispositivo, que no hacía nada.
- **v0.2.2** (2026-12-16): dispositivo: equipo (PC o Celular) y ubicación opcional; se muestra el equipo, la carpeta elegida y la carpeta completa de cada archivo en fuentes, "Se compara", resultados, Por carpeta, confirmar a mano, apartar, Apartados, historial y CSV (columna "Carpeta").
- **v0.2.1** (2026-12-16): fotos del Picker: "✋ Confirmar a mano" de a una o en bloque (hasta 300, con exclusión), estados "Para confirmar a mano" y "Confirmada a mano", casilla extra al apartar y columna `Confirmación` en el registro.
- **v0.2.0** (2026-12-12): bloque de versión nuevo (`plantilla/version-bloque.html`): aviso al abrir, al volver y cada 30 min; recarga sola una vez por versión si llegó una copia vieja (primeros 8 s, sin tocar); texto de web instalada.
- **v0.1.1**: Takeout desde Drive, **Parte 1**: botón "☁️ Elegir los .zip en Drive" (selector de Google, permiso `drive.file`), lectura por tramos (Range) del índice y los `.json`, clave de API en "Configurar acceso a Google", ayuda.
- **v0.1.0**: Revisar respaldos (con candados y "Apartar" reversible), Por carpeta, guardado de índices e historial (IndexedDB), alta en la caja de apps.
- **v0.0.2**: Comparación visual (dHash), pestaña Duplicados, HEIC/HEIF/AVIF.
- **v0.0.1**: Takeout (.zip con ZIP64 o carpeta), Picker de Google Fotos, carpeta/archivos locales, comparación por niveles, verificación de huella, CSV.
