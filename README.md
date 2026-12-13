# Muro del grupo

Aplicación del curso Ruta Todólogos: interfaz React, API y panel Django, PostgreSQL, pruebas y despliegue en Render.

## Desarrollo local

Requisitos: Python 3.12 o posterior y Node.js 22.

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```

Abre `http://127.0.0.1:8000`. El panel está en `/admin/` y la API en `/api/recados/`.

Para trabajar con React y Vite en modo desarrollo, deja Django encendido y, en otra terminal:

```powershell
cd frontend
npm ci
npm run dev
```

Abre la dirección de Vite que aparece en la terminal. Su proxy dirige `/api/` a Django. Para que Django sirva React en producción, desde `frontend` ejecuta `npm run build`; el resultado queda en `static/react/`.

## Funciones

- Publicar recados con autor, texto y avatar opcional de Pokémon.
- Mostrar los avatares desde PokeAPI y permitir dar “me gusta”.
- Eliminar recados y conservarlos en la base de datos.
- Administrar, buscar y filtrar recados en `/admin/`.
- Consultar y modificar datos mediante una API JSON.

## Base de datos y pruebas

En local se usa SQLite. Para usar PostgreSQL y Docker:

```powershell
docker compose up --build
```

En otro terminal puedes crear el administrador del contenedor con `docker compose exec web python manage.py createsuperuser`.

Ejecuta las comprobaciones desde la raíz:

```powershell
ruff check .
py -m pytest
```

Para las consultas SQL del curso:

```powershell
py consultas.py
```

## Publicación

El archivo `render.yaml` define el servicio Docker y la base PostgreSQL. Desde Render, crea un Blueprint usando este repositorio y proporciona las variables solicitadas para el administrador. Render compila el frontend con Node, recoge los estáticos Django, ejecuta migraciones y levanta Gunicorn.

El análisis para Google Colab está en `analisis/muro_colab.ipynb`. Actualiza la variable `MURO` con la dirección real de Render antes de ejecutar la celda.
