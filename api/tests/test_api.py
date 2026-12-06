"""Pruebas básicas del servicio API (ejecutar con: pytest api/tests)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from app import app  # noqa: E402


def cliente():
    app.config["TESTING"] = True
    return app.test_client()


def test_health_responde_ok():
    r = cliente().get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_documentos_devuelve_catalogo():
    r = cliente().get("/api/documentos")
    datos = r.get_json()
    assert r.status_code == 200
    assert datos["total"] == len(datos["documentos"]) > 0
    assert {"id", "titulo", "categoria"} <= set(datos["documentos"][0])


def test_documentos_filtra_por_categoria():
    r = cliente().get("/api/documentos?categoria=Normativa")
    docs = r.get_json()["documentos"]
    assert len(docs) > 0
    assert all(d["categoria"] == "Normativa" for d in docs)
