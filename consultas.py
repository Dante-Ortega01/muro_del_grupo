import os

import django
from django.db import connection

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

with connection.cursor() as cursor:
    print("Recados ordenados por likes:")
    cursor.execute("SELECT autor, texto, likes FROM recados_recado ORDER BY likes DESC")
    for fila in cursor.fetchall():
        print(fila)

    print("Recados por autor:")
    cursor.execute("SELECT autor, COUNT(*) FROM recados_recado GROUP BY autor")
    for fila in cursor.fetchall():
        print(fila)
