from flask import Flask, render_template
from flask_socketio import SocketIO
import random

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app, cors_allowed_origins="*")

# Configuración de entidades
MAX_ENTITIES = 10  # Máximo de entidades
entities = [
    {"name": f"Entidad {i}", "x": random.randint(0, 100), "y": random.randint(0, 100)}
    for i in range(MAX_ENTITIES)
]
PHASES = ["Amanecer", "Día", "Atardecer", "Anochecer", "Noche"]
PHASE_DURATION = 2  # Duración de cada fase en segundos

# Función para actualizar entidades
def phase_loop():
    while True:
        for phase in PHASES:
            # Seleccionar una entidad al azar y actualizar su ubicación
            entity = random.choice(entities)
            entity["x"] = random.randint(0, 100)
            entity["y"] = random.randint(0, 100)

            # Enviar actualización al frontend
            socketio.emit('entities_update', {
                'entities': entities,
                'phase': phase
            })

            # Esperar 2 segundos por fase
            socketio.sleep(PHASE_DURATION)


@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    # Iniciar el bucle de fases usando el manejador de tareas de SocketIO
    socketio.start_background_task(phase_loop)
    socketio.run(app, host='0.0.0.0', port=5000)
