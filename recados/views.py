import json
import re
from json import JSONDecodeError
from pathlib import Path

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods, require_POST

from .models import Recado
from .validaciones import recado_valido

MANIFEST = Path(__file__).resolve().parent.parent / "static" / "react" / ".vite" / "manifest.json"


def inicio(request):
    assets = {"script": "", "css": []}
    if MANIFEST.exists():
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        entry = manifest.get("index.html", manifest.get("src/main.jsx", {}))
        assets["script"] = f"react/{entry['file']}"
        assets["css"] = [f"react/{archivo}" for archivo in entry.get("css", [])]
    return render(request, "index.html", assets)


def como_diccionario(recado):
    return {
        "id": recado.id,
        "autor": recado.autor,
        "texto": recado.texto,
        "avatar": recado.avatar,
        "likes": recado.likes,
        "creado": recado.creado.isoformat(),
    }


@csrf_exempt
@require_http_methods(["GET", "POST"])
def lista(request):
    if request.method == "GET":
        recados = [como_diccionario(recado) for recado in Recado.objects.all()]
        return JsonResponse(recados, safe=False)

    try:
        datos = json.loads(request.body)
    except (JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"error": "El cuerpo debe ser JSON válido."}, status=400)
    if not isinstance(datos, dict):
        return JsonResponse({"error": "El cuerpo debe ser un objeto JSON."}, status=400)

    autor = datos.get("autor", "")
    texto = datos.get("texto", "")
    avatar = datos.get("avatar", "pikachu")
    if not isinstance(autor, str) or not autor.strip():
        return JsonResponse({"error": "El autor es obligatorio."}, status=400)
    if not isinstance(texto, str) or not recado_valido(texto):
        return JsonResponse({"error": "El recado debe tener entre 1 y 280 caracteres."}, status=400)
    if not isinstance(avatar, str):
        avatar = "pikachu"

    avatar = avatar.strip().lower()[:30]
    if not re.fullmatch(r"[a-z0-9-]+", avatar):
        avatar = "pikachu"

    recado = Recado.objects.create(
        autor=autor.strip()[:50], texto=texto.strip(), avatar=avatar or "pikachu"
    )
    return JsonResponse(como_diccionario(recado), status=201)


@csrf_exempt
@require_http_methods(["DELETE"])
def detalle(request, recado_id):
    eliminado, _ = Recado.objects.filter(id=recado_id).delete()
    if not eliminado:
        return JsonResponse({"error": "Recado no encontrado."}, status=404)
    return HttpResponse(status=204)


@csrf_exempt
@require_POST
def like(request, recado_id):
    from django.db.models import F

    actualizado = Recado.objects.filter(id=recado_id).update(likes=F("likes") + 1)
    if not actualizado:
        return JsonResponse({"error": "Recado no encontrado."}, status=404)
    return JsonResponse(como_diccionario(Recado.objects.get(id=recado_id)))
