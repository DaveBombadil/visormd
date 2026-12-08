# visormd

Un visor de Markdown **minimalista**: solo el documento.

Texto con *cursiva*, `código en línea`, ~~tachado~~ y un
[enlace externo](https://example.com).

> Una cita breve para comprobar el filete lateral.
> La segunda línea también se lee con calma.

## Formato

- Encabezados grandes y jerarquía clara.
- Listas, tablas y notas al pie.
- Código con ajuste de línea, sin contenido oculto.

- [x] Ventana sin botones ni menú
- [x] Navegación con teclado
- [ ] Búsqueda (fuera de alcance)

## Código

```sh
visormd documento.md
```

```python
def hola(nombre: str) -> None:
    print(f"Hola, {nombre}")
```

## Tabla

| Tecla | Acción |
| --- | --- |
| `i` | invertir colores |
| `+` / `-` | zoom |
| `w` | ancho de lectura o completo |
| `h` | ajustar al alto |

## Final

Fin del documento de ejemplo. Pulsa `i` para verlo en modo oscuro.
