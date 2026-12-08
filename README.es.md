# visormd

[English](README.md) · **Español** · [Web](https://davebombadil.github.io/visormd/) · [Releases](https://github.com/DaveBombadil/visormd/releases)

Visor de Markdown minimalista para Linux. Abre una ventana que contiene solo el
documento renderizado: sin botones, sin menú, sin barra de estado y sin barra de
desplazamiento. Se maneja con el teclado.

![visormd mostrando un documento](assets/screenshot.png)

## Características

- Markdown GFM: encabezados, tablas, listas de tareas, notas al pie, código,
  tachado, enlaces automáticos y HTML en crudo (filtrando etiquetas peligrosas).
- Imágenes y enlaces relativos resueltos respecto al archivo abierto.
- Zoom real de todo el documento (`+`/`-`), ancho de lectura o ancho completo
  (`w`) y ajuste al alto de la ventana (`h`).
- Modo oscuro instantáneo con `i`.
- Un solo script en Python; sin frameworks, sin build, sin dependencias de npm.

## Requisitos

Linux con:

- Python 3
- GTK 3 y PyGObject
- WebKit2GTK 4.1
- [`cmark-gfm`](https://github.com/github/cmark-gfm)

Probado en Omarchy/Arch con Hyprland y Wayland. En otras distribuciones,
instala los paquetes equivalentes de Gtk 3, WebKit2GTK 4.1, PyGObject y
`cmark-gfm`; los nombres varían.

## Instalación

Instala primero las dependencias (Arch/Omarchy):

```sh
sudo pacman -S python-gobject webkit2gtk-4.1 cmark-gfm
```

Luego clona e instala:

```sh
git clone https://github.com/DaveBombadil/visormd.git
cd visormd
make install          # copia el ejecutable a ~/.local/bin
```

`~/.local/bin` debe estar en el `PATH`. Para desarrollo se puede usar un enlace
simbólico y editar el script directamente:

```sh
ln -sf "$PWD/visormd" "$HOME/.local/bin/visormd"
```

Desinstalar:

```sh
make uninstall
```

## Uso

```sh
visormd documento.md
visormd -d documento.md        # empezar en modo oscuro
visormd -                      # leer Markdown por stdin
cat documento.md | visormd
visormd documento.md &         # no bloquear la terminal
visormd directorio/            # abre README.md si existe
visormd examples/demo.md       # probar el ejemplo incluido
```

El proceso ocupa la terminal hasta que cierras la ventana. Los enlaces externos
se abren en el navegador; los internos (`#seccion`) saltan al encabezado.

## Teclas

| Tecla | Acción |
| --- | --- |
| `↑` / `↓` | desplazar tres líneas |
| `PgUp` / `PgDn` | desplazar una página |
| `Espacio` / `Shift+Espacio` | página abajo / arriba |
| `Home` / `End` | inicio / final |
| `i` / `I` | invertir colores (claro ↔ oscuro) |
| `+` / `=` o teclado numérico `+` | zoom in de todo el documento |
| `-` / `_` o teclado numérico `-` | zoom out |
| `w` / `W` | ancho de lectura ↔ ancho completo |
| `h` / `H` | encoger el documento para que quepa a lo alto |
| `0` o teclado numérico `0` | restablecer zoom y ancho |
| `q` / `Esc` | cerrar |

El zoom escala el documento completo, no solo la letra. `h` solo reduce el zoom
(el documento se encoge para caber en la ventana; en documentos largos el texto
puede quedar muy pequeño) y `0` vuelve al tamaño normal.

Las teclas actúan sobre la ventana enfocada. Si alguna no responde, haz clic en
el documento o vuelve a enfocar la ventana; el visor recupera el foco del teclado
automáticamente.

También funcionan la rueda del ratón y el desplazamiento táctil. No hay barra de
desplazamiento: el documento es todo lo que se ve.

## Cómo funciona

`cmark-gfm` convierte el Markdown a HTML y WebKit2GTK lo muestra dentro de una
ventana GTK. La tipografía, los márgenes y los colores se definen con CSS; la
navegación y los comandos se implementan con JavaScript dentro de la página y con
un puente mínimo hacia GTK para el zoom y el cierre.

No crea configuración ni guarda estado: el zoom, el ancho, la posición y el modo
oscuro viven solo durante la sesión.

## Limitaciones

- Depende de `cmark-gfm`; no incluye su propio parser.
- No tiene búsqueda, índice ni edición: es solo un visor.
- `h` no amplía documentos que ya caben a lo alto; solo los encoge.
- Las teclas requieren que la ventana tenga el foco.
- La ayuda de línea de comandos y los mensajes de error están en inglés.

## Licencia

MIT. Consulta [LICENSE](LICENSE).

## Contribuir

Se aceptan issues y pull requests. Mantén el espíritu del proyecto: una ventana,
un documento, teclado y poco más. Incluye una captura o una descripción clara si
el cambio afecta a la interfaz.
