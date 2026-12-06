# Blog Django

Proyecto base de un blog web hecho con Django, para la Diplomatura de Python de CoderHouse.

## Descripción

Este repositorio tiene la estructura inicial del blog: el proyecto Django `blog_project` y la app `posts`, ya registrada y con el idioma y la zona horaria configurados en español (Argentina).

Por ahora no tiene modelos, vistas ni templates. Se van agregando en las próximas entregas.

## Requisitos

- Python 3.12 o superior
- Git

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

Abrir en el navegador: http://127.0.0.1:8000/

Para cortar el servidor: `Ctrl + C`.

> En la terminal puede aparecer un aviso de migraciones sin aplicar. Es normal en esta etapa, todavía no se usa la base de datos.

## Estructura

```
blog-django/
├── manage.py
├── requirements.txt
├── blog_project/     # configuración del proyecto (settings, urls)
└── posts/            # app de las publicaciones del blog
```

## Aplicaciones

- `posts`: app principal del blog. Va a manejar las publicaciones (crear, listar, editar y borrar posts).

## Configuración

En `blog_project/settings.py`:

- `INSTALLED_APPS` incluye `'posts.apps.PostsConfig'`
- `LANGUAGE_CODE = 'es-ar'`
- `TIME_ZONE = 'America/Argentina/Buenos_Aires'`
