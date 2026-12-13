# Notas de la Pre-entrega 8

En esta entrega el blog pasó de mostrar la pantalla de bienvenida de Django a tener dos páginas propias (Inicio y Acerca de), con un template base, un menú y estilos CSS. Acá dejo cómo entendí el recorrido completo.

## El recorrido de un pedido

Cuando hago clic en "Acerca de", pasa esto:

```mermaid
sequenceDiagram
    participant N as Navegador
    participant P as blog_project/urls.py
    participant A as posts/urls.py
    participant V as posts/views.py
    participant T as Templates
    participant S as staticfiles

    N->>P: GET /acerca/
    Note over P: path("", include("posts.urls"))
    P->>A: delega las rutas de la app
    Note over A: path("acerca/", views.acerca, name="acerca")
    A->>V: llama a acerca(request)
    Note over V: render(request, "posts/acerca.html")
    V->>T: arma acerca.html sobre base.html
    Note over T: extends, block y static
    T-->>N: 200 OK con el HTML
    Note over N: lee el link al CSS y hace otro pedido
    N->>S: GET /static/posts/css/estilos.css
    Note over S: lo busca en posts/static/
    S-->>N: 200 OK con el CSS
```

Son **dos pedidos**, no uno:

1. **La página.** Django revisa `blog_project/urls.py`, que con `include()` le pasa el pedido a las rutas de la app. En `posts/urls.py` encuentra `"acerca/"` y ejecuta la vista. La vista usa `render()`, que toma `acerca.html`, ve que extiende de `base.html` y mete su contenido en los bloques de la base. Al navegador le llega HTML ya armado, sin ninguna etiqueta `{% %}`.
2. **El CSS.** El navegador lee el HTML, encuentra el `<link>` que generó `{% static %}` y pide el archivo por su cuenta. Este pedido no pasa por `urls.py` ni por ninguna vista: lo atiende la app `staticfiles` y devuelve el archivo tal cual.

## Qué viaja por la red

Lo que va y viene son mensajes HTTP de texto. Así se ven los del primer pedido (lo comprobé en la pestaña Red de las herramientas de desarrollador):

**Pedido** (navegador a Django)

```http
GET /acerca/ HTTP/1.1
Host: 127.0.0.1:8000
Accept: text/html
```

**Respuesta** (Django al navegador)

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8

<!DOCTYPE html>
<html lang="es">
...
<link rel="stylesheet" href="/static/posts/css/estilos.css">
...
```

- La primera línea del pedido dice qué se pide: método (`GET`), ruta y versión.
- La primera línea de la respuesta trae el código de estado: `200` si salió bien, `404` si no encontró la ruta o el archivo.
- `Content-Type` le dice al navegador qué recibió: `text/html` en el primer pedido y `text/css` en el segundo.
- En el pedido del CSS aparece la cabecera `Referer: http://127.0.0.1:8000/acerca/`, que muestra que ese pedido salió de leer la página.

## Qué hace cada pieza

| Archivo | Línea clave | Para qué |
|---|---|---|
| `blog_project/urls.py` | `path("", include("posts.urls"))` | conecta las rutas de la app con el proyecto |
| `posts/urls.py` | `path("acerca/", views.acerca, name="acerca")` | une una dirección con una vista y le da un nombre |
| `posts/views.py` | `render(request, "posts/acerca.html")` | devuelve el template como respuesta |
| `base.html` | `{% block content %}{% endblock %}` | deja el hueco que completa cada página |
| `acerca.html` | `{% extends 'posts/base.html' %}` | hereda la estructura de la base |
| `base.html` | `{% url 'acerca' %}` | arma el link del menú a partir del nombre de la ruta |
| `base.html` | `{% load static %}` y `{% static '...' %}` | arma la dirección del CSS |

## Decisiones que tomé

- **Carpetas con el nombre de la app** (`templates/posts/` y `static/posts/`): Django junta los templates y estáticos de todas las apps, así que el subnivel evita choques si después agrego otra app con un `inicio.html` o un `estilos.css`.
- **Links con `{% url %}`** en vez de escribir `/acerca/` a mano: si cambio la dirección en `urls.py`, el menú se actualiza solo.
- **Un segundo bloque, `titulo`**, para el título de la pestaña: `acerca.html` lo redefine y `inicio.html` no, así que usa el valor por defecto de la base ("Mi Blog").
