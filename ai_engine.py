import os
import json
import re

CATEGORIES = ["Acceso a la cuenta", "Pagos y facturación", "Problema técnico", "Información general", "Otros"]
PRIORITIES = ["Alta", "Media", "Baja"]

def _demo_analysis(message):
    text = message.lower()
    if any(w in text for w in ["contraseña", "password", "ingresar", "acceder", "cuenta", "login"]):
        category = "Acceso a la cuenta"
    elif any(w in text for w in ["pago", "cobro", "factura", "tarjeta", "reembolso"]):
        category = "Pagos y facturación"
    elif any(w in text for w in ["error", "falla", "no funciona", "aplicación", "app", "sistema"]):
        category = "Problema técnico"
    elif any(w in text for w in ["horario", "información", "consulta", "dirección"]):
        category = "Información general"
    else:
        category = "Otros"
    urgent_words = ["urgente", "bloqueado", "fraude", "no puedo", "no funciona", "perdí"]
    priority = "Alta" if any(w in text for w in urgent_words) else ("Media" if len(text) > 100 else "Baja")
    summary = message.strip()
    if len(summary) > 180:
        summary = summary[:177].rsplit(" ", 1)[0] + "..."
    reply = ("Hola, gracias por contactarnos. Hemos registrado tu solicitud y estamos revisando el caso. "
             "Te compartiremos los siguientes pasos lo antes posible.")
    if category == "Acceso a la cuenta":
        reply = ("Hola, gracias por escribirnos. Para recuperar el acceso, utiliza la opción «¿Olvidaste tu contraseña?» "
                 "en la pantalla de inicio de sesión. Si el problema continúa, nuestro equipo revisará tu caso.")
    return {"category": category, "priority": priority, "summary": summary,
            "suggested_reply": reply, "source": "demo"}

def analyze_request(message):
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        return _demo_analysis(message)
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        prompt = f"""Analiza esta solicitud de soporte. Responde SOLO JSON válido con estas claves:
category (elige exactamente una: {CATEGORIES}),
priority (elige exactamente una: {PRIORITIES}),
summary (máximo 35 palabras),
suggested_reply (respuesta empática y concreta en español).
No inventes políticas, datos ni acciones realizadas. Si falta información, solicita aclaración.
Solicitud: {message}"""
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            input=prompt
        )
        raw = response.output_text.strip()
        raw = re.sub(r"^```(?:json)?|```$", "", raw, flags=re.MULTILINE).strip()
        data = json.loads(raw)
        category = data.get("category") if data.get("category") in CATEGORIES else "Otros"
        priority = data.get("priority") if data.get("priority") in PRIORITIES else "Media"
        return {"category": category, "priority": priority,
                "summary": str(data.get("summary", message))[:300],
                "suggested_reply": str(data.get("suggested_reply", "Gracias por contactarnos. Revisaremos tu solicitud."))[:1000],
                "source": "openai"}
    except Exception:
        # El prototipo sigue siendo utilizable si la API no está disponible.
        return _demo_analysis(message)
