import json

import pytest


@pytest.mark.django_db
def test_publicar_y_leer(client):
    respuesta = client.post(
        "/api/recados/",
        data=json.dumps({"autor": "Ana", "texto": "Hola", "avatar": "eevee"}),
        content_type="application/json",
    )
    assert respuesta.status_code == 201
    creado = respuesta.json()
    assert creado["autor"] == "Ana"
    assert creado["avatar"] == "eevee"
    assert client.get("/api/recados/").json()[0]["id"] == creado["id"]


@pytest.mark.django_db
def test_recado_vacio_no_se_publica(client):
    respuesta = client.post(
        "/api/recados/",
        data=json.dumps({"autor": "Ana", "texto": " "}),
        content_type="application/json",
    )
    assert respuesta.status_code == 400


@pytest.mark.django_db
def test_like_suma_uno(client):
    nuevo = client.post(
        "/api/recados/",
        data=json.dumps({"autor": "Luis", "texto": "¿Hay tarea?"}),
        content_type="application/json",
    ).json()
    respuesta = client.post(f"/api/recados/{nuevo['id']}/like/")
    assert respuesta.json()["likes"] == 1


@pytest.mark.django_db
def test_eliminar_recado(client):
    nuevo = client.post(
        "/api/recados/",
        data=json.dumps({"autor": "Luis", "texto": "Aviso"}),
        content_type="application/json",
    ).json()
    respuesta = client.delete(f"/api/recados/{nuevo['id']}/")
    assert respuesta.status_code == 204
    ids = [recado["id"] for recado in client.get("/api/recados/").json()]
    assert nuevo["id"] not in ids
