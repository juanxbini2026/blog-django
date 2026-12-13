# Blog Django

Proyecto base de un blog web hecho con Django, para la Diplomatura de Python de CoderHouse.

## Descripción

Este repositorio tiene el blog en construcción: el proyecto Django `blog_project` y la app `posts`, con el idioma y la zona horaria configurados en español (Argentina).

Por ahora el sitio tiene dos páginas, Inicio y Acerca de, armadas con templates que heredan de un template base, un menú de navegación y estilos CSS. Todavía no usa base de datos: los modelos se agregan en las próximas entregas.

## Requisitos

- Python 3.12 o superior (Django 6.1.4, la versión que usa el proyecto, no funciona con versiones anteriores)
- Git

Para ver qué versión de Python tenés instalada:

```bash
python --version
```

Si tenés varias versiones instaladas en Windows, podés crear el entorno virtual con una en particular usando `py -3.12 -m venv venv` en lugar del comando de abajo.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/juanxbini2026/blog-django.git
```

Entrar a la carpeta del proyecto:

```bash
cd blog-django
```

Crear el entorno virtual:

```bash
python -m venv venv
```

Activar el entorno virtual.

En Windows (PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source venv/bin/activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecutar el proyecto

Levantar el servidor de desarrollo:

```bash
python manage.py runserver
```

Páginas disponibles:

- Inicio: http://127.0.0.1:8000/
- Acerca de: http://127.0.0.1:8000/acerca/

Para cortar el servidor: `Ctrl + C`.

> En la terminal puede aparecer un aviso de migraciones sin aplicar. Es normal en esta etapa, todavía no se usa la base de datos.

## Estructura

```
blog-django/
├── manage.py
├── requirements.txt
├── blog_project/     # configuración del proyecto (settings, urls)
├── docs/             # notas de las entregas
└── posts/            # app de las publicaciones del blog
    ├── urls.py       # rutas de la app
    ├── views.py      # vistas inicio y acerca
    ├── templates/posts/
    │   ├── base.html     # estructura común: menú, bloques y CSS
    │   ├── inicio.html
    │   └── acerca.html
    └── static/posts/css/
        └── estilos.css
```

## Aplicaciones

- `posts`: app principal del blog. Va a manejar las publicaciones (crear, listar, editar y borrar posts).

## Configuración

En `blog_project/settings.py`:

- `INSTALLED_APPS` incluye `'posts.apps.PostsConfig'`
- `LANGUAGE_CODE = 'es-ar'`
- `TIME_ZONE = 'America/Argentina/Buenos_Aires'`

## Notas de las entregas

- [Pre-entrega 8](docs/notas_preentrega_8.md): cómo viaja un pedido desde el navegador hasta Django (rutas, vistas, templates y archivos estáticos), con un diagrama y los mensajes HTTP.
