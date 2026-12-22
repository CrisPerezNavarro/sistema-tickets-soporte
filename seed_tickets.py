import sqlite3
from datetime import datetime

DB_NAME = "tickets.db"

EJEMPLOS = [
    (
        "Error 502 al consultar catálogo",
        "Usuarios reportan intermitencia al cargar el listado de productos en horario pico.",
        "Alta",
        "Escalado",
        "Se reproduce tras 30s de espera; se escala a infraestructura por posible timeout de gateway.",
    ),
    (
        "No carga reporte mensual en exportador",
        "Al descargar el CSV consolidado el archivo sale vacío.",
        "Media",
        "En diagnóstico",
        "Revisando filtro de fechas en consulta SQL; pendiente validar zona horaria.",
    ),
    (
        "Sesión caduca antes de tiempo en móvil",
        "Algunos clientes deben iniciar sesión cada pocos minutos.",
        "Baja",
        "Resuelto",
        "Desfase de reloj en dispositivo del usuario; se documentó en base de conocimiento.",
    ),
]


def seed():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descripcion TEXT NOT NULL,
            prioridad TEXT NOT NULL,
            estado TEXT NOT NULL DEFAULT 'Abierto',
            diagnostico TEXT DEFAULT '',
            fecha_creacion TEXT NOT NULL
        )
    """)

    existente = conn.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
    if existente > 0:
        print(f"La base ya tiene {existente} ticket(s). No se insertaron duplicados.")
        conn.close()
        return

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
    conn.executemany(
        """
        INSERT INTO tickets (titulo, descripcion, prioridad, estado, diagnostico, fecha_creacion)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        [(t, d, p, e, diag, fecha) for (t, d, p, e, diag) in EJEMPLOS],
    )
    conn.commit()
    conn.close()
    print(f"Se insertaron {len(EJEMPLOS)} tickets de ejemplo en {DB_NAME}.")


if __name__ == "__main__":
    seed()