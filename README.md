# Aplicativo Web con DJANGO

## Paso a paso para iniciar un proyecto en Django

- Crear ambiente virtual
- Instalar Django
- Crear directorio 'src' (mkdir src)
- Entrar a directorio creado 'src' (cd src)
- Iniciar proyecto (django-admin startproject nombre_proyecto)
- Se creará un .py llamado 'manage' desde donde se administrara todo el proyecto
- Iniciar el servidor, ingresar a la carpeta proyecto (python manage.py runserver)
- Se lanzará una alrte indicando que se tienen 18 migraciones no aplicadas, lo que puede hacer que el proyecto no funcione correctamente
- Para migrar los archivos se debe de ejecutar el siguiente codigo (python manage.py migrate)
- Crear usuario y contraseña (python manage.py createsuperuser)
- Desde la siguiente URL podremos administrar Django (http://127.0.0.1:8000/admin/)


## Iniciar y Construir aplicativo

- python manage.py startapp base
- Conectar ambos archivos (base y proyecto)
  - proyecto > settings.py
    - Dentro de la lista "INSTALLED_APPS" agregar "base.apps.BaseConfig" lo cual apunta a la clase dentro del archivo apps.py llamado BaseConfig
- Crear un archivo en base .py llamado urls.py, como aparece en el directorio proyecto
- Dentro del archivo urls. importar path desde django.urls y todos los componentes dentro de base.views.py
- Dentro de los paths en en proyecto.urls.py ingresar o llamar dentro de la lista cada url creada
- En base.views importar HttpResponse y desde ahi crear las vistas

## Creacion de base de datos

- Desde base.models.py se creara todo lo relacionado a base datos
  - Crear una clase, que tenga como argumento models.Model (models, se importa desde django.db)
- Crear base de datos (python manage.py makemigrations)
- Migrarla al sitio (python manage.py migrate)
- En base.admin.py registrar la base de datos

## Configurar las vistas

- En base.views.py, se hace la importacion de ListView, ya que con el podemos hacer o tener un mejor manejo de las listas en el Front
- Dentro de la carpeta base crear una nueva carpeta llamada templates (este nombre es obligatorio) y dentro de esa carpeta crear una nueva llamada base

## Detalles importantes

- El csrf_token, evita que falsificacion o que usuarios desconocidos puedan usar la plataforma
