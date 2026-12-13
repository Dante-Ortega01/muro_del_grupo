from django.db import migrations


def crear_recados(apps, schema_editor):
    Recado = apps.get_model("recados", "Recado")
    ejemplos = [
        ("Ana", "Hola a todos, ¡bienvenidos al muro!", "eevee", 3),
        ("Luis", "¿Hay tarea para mañana?", "snorlax", 1),
        ("Dante", "Que tengan un excelente día", "pikachu", 5),
    ]
    for autor, texto, avatar, likes in ejemplos:
        Recado.objects.get_or_create(
            autor=autor,
            texto=texto,
            defaults={"avatar": avatar, "likes": likes},
        )


class Migration(migrations.Migration):
    dependencies = [("recados", "0001_initial")]
    operations = [migrations.RunPython(crear_recados, migrations.RunPython.noop)]
