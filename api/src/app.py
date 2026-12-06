"""API Flask del catálogo simulado de documentos de la unidad administrativa.

Endpoints:
  GET /health          -> estado del servicio
  GET /api/documentos  -> catálogo simulado (admite ?categoria=<nombre>)
Los datos son ficticios y se mantienen en memoria: no hay base de datos.
"""
import os
from flask import Flask, jsonify, request

app = Flask(__name__)

# Datos simulados (ficticios)
DOCUMENTOS = [
    {"id": 1, "titulo": "Reglamento interno de la unidad", "categoria": "Normativa", "version": "3.1", "estado": "Vigente"},
    {"id": 2, "titulo": "Procedimiento de solicitud de permisos", "categoria": "Procedimientos", "version": "2.0", "estado": "Vigente"},
    {"id": 3, "titulo": "Formulario de rendición de gastos", "categoria": "Formularios", "version": "1.4", "estado": "Vigente"},
    {"id": 4, "titulo": "Acta de reunión mensual (ejemplo)", "categoria": "Actas", "version": "1.0", "estado": "Archivado"},
    {"id": 5, "titulo": "Manual de uso de carpetas compartidas", "categoria": "Procedimientos", "version": "1.2", "estado": "En revisión"},
    {"id": 6, "titulo": "Política de resguardo de información", "categoria": "Normativa", "version": "2.3", "estado": "Vigente"},
]


@app.get("/health")
def health():
    """Comprobación de estado usada por healthchecks y por el pipeline."""
    return jsonify(status="ok", servicio="api", entorno=os.getenv("APP_ENV", "local")), 200


@app.get("/api/documentos")
def listar_documentos():
    """Devuelve el catálogo; permite filtrar por categoría."""
    categoria = request.args.get("categoria")
    datos = DOCUMENTOS
    if categoria:
        datos = [d for d in DOCUMENTOS if d["categoria"].lower() == categoria.lower()]
    categorias = sorted({d["categoria"] for d in DOCUMENTOS})
    return jsonify(total=len(datos), categorias=categorias, documentos=datos), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("API_PORT", "5000")))
