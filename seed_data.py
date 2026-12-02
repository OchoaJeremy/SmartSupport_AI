
from database import (
    init_db,
    create_ticket,
    list_tickets,
    update_ticket_status
)

# Meta: llegar a 30 solicitudes en total.
# Tu base de datos actualmente tiene 7.
# Este script agregará exactamente 23.

solicitudes = [
    # ACCESO A LA CUENTA: 6
    ("María Fernández", "Cuenta bloqueada",
     "Mi cuenta fue bloqueada después de varios intentos de inicio de sesión.",
     "Acceso a la cuenta", "Alta", "Resuelta"),

    ("Pedro Salazar", "Problemas con contraseña",
     "No puedo restablecer mi contraseña y el correo de recuperación no llega.",
     "Acceso a la cuenta", "Alta", "Resuelta"),

    ("Lucía Torres", "Error de autenticación",
     "El sistema indica que mis credenciales son incorrectas aunque son las mismas de siempre.",
     "Acceso a la cuenta", "Media", "Resuelta"),

    ("Andrés Molina", "Actualizar correo",
     "Necesito cambiar el correo electrónico asociado a mi cuenta.",
     "Acceso a la cuenta", "Media", "Resuelta"),

    ("Camila Rojas", "Recuperar usuario",
     "Olvidé mi nombre de usuario y necesito recuperar el acceso.",
     "Acceso a la cuenta", "Baja", "Resuelta"),

    ("Diego Vargas", "Acceso desde otro dispositivo",
     "No puedo iniciar sesión desde mi nuevo teléfono móvil.",
     "Acceso a la cuenta", "Media", "En proceso"),

    # PAGOS Y FACTURACIÓN: 4
    ("Valeria Castro", "Cobro duplicado",
     "Me realizaron dos cargos por una misma compra y necesito una revisión urgente.",
     "Pagos y facturación", "Alta", "Resuelta"),

    ("Jorge Medina", "Pago rechazado",
     "Mi tarjeta fue rechazada al intentar pagar mi factura.",
     "Pagos y facturación", "Alta", "En proceso"),

    ("Daniela Ruiz", "Solicitar comprobante",
     "Necesito descargar el comprobante de mi último pago.",
     "Pagos y facturación", "Media", "Resuelta"),

    ("Roberto Díaz", "Consulta de facturación",
     "Quisiera conocer el detalle de los conceptos incluidos en mi última factura.",
     "Pagos y facturación", "Baja", "En proceso"),

    # PROBLEMA TÉCNICO: 6
    ("Andrea Flores", "Aplicación se cierra",
     "La aplicación se cierra inesperadamente cada vez que intento abrirla.",
     "Problema técnico", "Alta", "Resuelta"),

    ("Miguel Herrera", "Error al cargar información",
     "La plataforma demora demasiado y no termina de cargar los datos.",
     "Problema técnico", "Media", "Resuelta"),

    ("Paola Núñez", "Problema de conexión",
     "La aplicación muestra errores de conexión incluso con internet estable.",
     "Problema técnico", "Media", "Resuelta"),

    ("Fernando León", "Pantalla en blanco",
     "Al ingresar al módulo principal aparece una pantalla completamente blanca.",
     "Problema técnico", "Baja", "Resuelta"),

    ("Gabriela Soto", "Botones no responden",
     "Algunos botones de la plataforma no responden cuando intento utilizarlos.",
     "Problema técnico", "Baja", "Resuelta"),

    ("Ricardo Vega", "Error al guardar cambios",
     "Intento actualizar mis datos, pero el sistema muestra un error al guardar.",
     "Problema técnico", "Media", "En proceso"),

    # INFORMACIÓN GENERAL: 4
    ("Elena Paredes", "Horarios de atención",
     "Quisiera saber cuáles son los horarios de atención al cliente.",
     "Información general", "Alta", "Resuelta"),

    ("Oscar Campos", "Información sobre servicios",
     "Necesito conocer qué servicios ofrece actualmente la plataforma.",
     "Información general", "Media", "Resuelta"),

    ("Patricia Silva", "Canales de contacto",
     "¿Qué otros canales puedo utilizar para comunicarme con soporte?",
     "Información general", "Baja", "Resuelta"),

    ("Manuel Reyes", "Consulta de procedimiento",
     "Quisiera conocer los pasos para actualizar mis datos personales.",
     "Información general", "Media", "En proceso"),

    # OTROS: 3
    ("Natalia Cruz", "Solicitud de asistencia",
     "Necesito ayuda con una consulta que no corresponde a las categorías disponibles.",
     "Otros", "Media", "Resuelta"),

    ("Sebastián Ponce", "Reclamo de servicio",
     "Deseo presentar un reclamo por una experiencia insatisfactoria con el servicio.",
     "Otros", "Baja", "Resuelta"),

    ("Claudia Rivas", "Incidente no identificado",
     "Tengo un inconveniente que no logro identificar y necesito asistencia.",
     "Otros", "Media", "En proceso"),
]


def main():
    init_db()

    existentes = list_tickets(limit=1000)
    total_actual = len(existentes)

    if total_actual == 30:
        print("La base de datos ya tiene 30 solicitudes.")
        print("No se agregaron registros duplicados.")
        return

    if total_actual != 7:
        print(f"Actualmente tienes {total_actual} solicitudes.")
        print("Este script está preparado para una base de datos con 7.")
        print("No se realizaron cambios para evitar duplicados.")
        return

    for customer, subject, message, category, priority, status in solicitudes:

        analysis = {
            "category": category,
            "priority": priority,
            "summary": message[:177] + "..." if len(message) > 180 else message,
            "suggested_reply": (
                f"Hola {customer.split()[0]}, gracias por contactarnos. "
                "Hemos registrado tu solicitud y nuestro equipo "
                "te ayudará a resolver este inconveniente."
            ),
            "source": "demo"
        }

        ticket_id = create_ticket(
            customer,
            subject,
            message,
            analysis
        )

        if status == "Resuelta":
            update_ticket_status(ticket_id, "Resuelta")

    final = list_tickets(limit=1000)

    print("\n================================")
    print("SMARTSUPPORT AI - CARGA COMPLETA")
    print("================================")
    print(f"Solicitudes anteriores: {total_actual}")
    print(f"Solicitudes agregadas: {len(solicitudes)}")
    print(f"Total final: {len(final)}")
    print("================================")


if __name__ == "__main__":
    main()
