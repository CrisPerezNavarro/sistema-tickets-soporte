# Mini Sistema de Tickets e Incidencias

Aplicación web ligera para el registro, seguimiento, filtrado y diagnóstico inicial de tickets de soporte técnico.

## Características
- **API REST** con Flask (`GET`, `POST`, `PUT`, `DELETE`).
- **Persistencia local** con SQLite (creación automática de la base de datos).
- **Gestión de estados** (*Abierto*, *En diagnóstico*, *Escalado*, *Resuelto*) y campo de **notas de diagnóstico / causa raíz**.
- **Filtros dinámicos** por prioridad y estado.

## Tecnologías
- Python 3 / Flask
- SQLite3
- HTML5 / CSS3 / JavaScript (Fetch API)

## Instalación y ejecución
```bash
git clone https://github.com/CrisPerezNavarro/sistema-tickets-soporte.git
cd mini-sistema-tickets
python -m venv venv
# En Windows: venv\Scripts\activate
# En Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
python app.py