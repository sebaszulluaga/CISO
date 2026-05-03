# 🛡️ Portfolio Ejecutivo — Enfoque CISO

Portfolio orientado a liderazgo ejecutivo en ciberseguridad, construido con Python + Flask.

## 🚀 Instalación

```bash
pip install -r requirements.txt
python app.py
# Abre: http://localhost:5000
```

## ✏️ Personalización rápida

### 1. Tu información — edita `app.py`
```python
CONFIG = {
    "name": "Tu Nombre",
    "credentials": "CISSP | CISM | CEH",
    "title": "Senior Cybersecurity Leader",
    "tagline": "I translate cyber risk into business decisions.",
    "github": "https://github.com/tuusuario",
    "linkedin": "https://linkedin.com/in/tuusuario",
    "email": "tu@email.com",
    "risk_reduced": "$8.2M",
    "incidents_handled": 47,
    "years_exp": 4,
    "frameworks": 8,
}
```

### 2. Agregar proyectos — edita `static/data/projects.json`

Cada proyecto debe tener:
```json
{
  "id": 7,
  "title": "Nombre del proyecto",
  "category": "governance",   // governance | strategy | operations | cloud
  "tags": ["Risk", "Python"],
  "summary": "Qué hiciste.",
  "impact": "Resultado medible (números reales)",
  "business_value": "Valor para el negocio en términos ejecutivos",
  "frameworks": ["NIST CSF", "ISO 27001"],
  "difficulty": "Strategic",  // Strategic | Operational | Technical
  "date": "2025-Q2",
  "github": null,
  "writeup": "#",
  "icon": "shield"            // shield | activity | layers | users | cloud | alert-triangle
}
```

### Consejo CISO 💡
Siempre incluye métricas reales:
- ❌ "Implementé un sistema de detección"
- ✅ "Reducción del 73% en MTTR — de 6 horas a 97 minutos"

## 🌐 Deploy

- **Railway**: `railway up`  
- **Render**: Conecta tu repo de GitHub  
- **Heroku**: `git push heroku main`

## 📁 Estructura

```
portfolio-exec/
├── app.py                  # Backend + CONFIG aquí
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    └── data/
        └── projects.json   # ← Agrega proyectos aquí
```
