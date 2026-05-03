#!/usr/bin/env python3
"""
Portfolio Ejecutivo de Ciberseguridad — Enfoque CISO
Edita CONFIG para personalizar. Agrega proyectos en static/data/projects.json
"""

from flask import Flask, render_template, jsonify, request
import json, os

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECTS_FILE = os.path.join(BASE_DIR, "static", "data", "projects.json")

# ─── CONFIGURA TU INFORMACIÓN AQUÍ ──────────────────────────────────────────
CONFIG = {
    # Identidad
    "name": "Jhon Sebastian Zuluaga",
    "credentials": "CISSP | CISM | CEH",        # Tus certificaciones
    "title": "Senior Cybersecurity Leader",
    "subtitle": "Future Chief Information Security Officer",
    "tagline": "I translate cyber risk into business decisions.",

    # Links
    "github": "https://github.com/sebaszulluaga",
    "linkedin": "https://linkedin.com/in/sebaszulluaga",
    "email": "tu@email.com",

    # Métricas ejecutivas (las que impresionan a un board)
    "risk_reduced": "$8.2M",     # Riesgo mitigado en valor
    "incidents_handled": 47,      # Incidentes gestionados
    "years_exp": 4,
    "frameworks": 8,              # Frameworks implementados

    # Áreas de expertise (para la sección de value proposition)
    "expertise": [
        "Governance, Risk & Compliance",
        "Security Architecture",
        "Incident Response & Crisis Management",
        "Cloud Security (AWS / Azure)",
        "Security Awareness & Culture",
        "Executive Communication & Board Reporting",
    ],
}
# ────────────────────────────────────────────────────────────────────────────

def load_projects():
    with open(PROJECTS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

@app.route("/")
def index():
    return render_template("index.html", config=CONFIG)

@app.route("/api/projects")
def get_projects():
    category = request.args.get("category", "all")
    projects = load_projects()
    if category != "all":
        projects = [p for p in projects if p["category"] == category]
    return jsonify(projects)

@app.route("/api/stats")
def get_stats():
    projects = load_projects()
    return jsonify({
        "total": len(projects),
        "by_category": {p["category"]: sum(1 for x in projects if x["category"] == p["category"]) for p in projects}
    })

if __name__ == "__main__":
    print("\n🛡️  Portfolio Ejecutivo corriendo...")
    print("   Abre: http://localhost:5000\n")
    app.run(debug=True, port=5000)
