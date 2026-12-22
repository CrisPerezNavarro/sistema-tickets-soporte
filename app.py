from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB_NAME = "tickets.db"


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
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
    conn.commit()
    conn.close()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/tickets", methods=["GET"])
def listar_tickets():
    estado = request.args.get("estado", "")
    prioridad = request.args.get("prioridad", "")

    query = "SELECT * FROM tickets WHERE 1=1"
    params = []

    if estado:
        query += " AND estado = ?"
        params.append(estado)
    if prioridad:
        query += " AND prioridad = ?"
        params.append(prioridad)

    query += " ORDER BY id DESC"

    conn = get_db_connection()
    tickets = [dict(row) for row in conn.execute(query, params).fetchall()]
    conn.close()
    return jsonify(tickets)


@app.route("/api/tickets", methods=["POST"])
def crear_ticket():
    data = request.get_json()
    if not data or not data.get("titulo") or not data.get("descripcion"):
        return jsonify({"error": "Título y descripción son obligatorios"}), 400

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
    conn = get_db_connection()
    cursor = conn.execute(
        """
        INSERT INTO tickets (titulo, descripcion, prioridad, estado, diagnostico, fecha_creacion)
        VALUES (?, ?, ?, 'Abierto', '', ?)
        """,
        (data["titulo"], data["descripcion"], data.get("prioridad", "Media"), fecha),
    )
    conn.commit()
    nuevo_id = cursor.lastrowid
    conn.close()
    return jsonify({"id": nuevo_id, "mensaje": "Ticket creado correctamente"}), 201


@app.route("/api/tickets/<int:ticket_id>", methods=["PUT"])
def actualizar_ticket(ticket_id):
    data = request.get_json()
    conn = get_db_connection()
    ticket = conn.execute("SELECT * FROM tickets WHERE id = ?", (ticket_id,)).fetchone()
    if not ticket:
        conn.close()
        return jsonify({"error": "Ticket no encontrado"}), 404

    estado = data.get("estado", ticket["estado"])
    diagnostico = data.get("diagnostico", ticket["diagnostico"])

    conn.execute(
        "UPDATE tickets SET estado = ?, diagnostico = ? WHERE id = ?",
        (estado, diagnostico, ticket_id),
    )
    conn.commit()
    conn.close()
    return jsonify({"mensaje": "Ticket actualizado"})


@app.route("/api/tickets/<int:ticket_id>", methods=["DELETE"])
def eliminar_ticket(ticket_id):
    conn = get_db_connection()
    conn.execute("DELETE FROM tickets WHERE id = ?", (ticket_id,))
    conn.commit()
    conn.close()
    return jsonify({"mensaje": "Ticket eliminado"})


if __name__ == "__main__":
    init_db()
    app.run(debug=True)