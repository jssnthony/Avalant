from flask import Flask, render_template
from flask_socketio import SocketIO
import random

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app, cors_allowed_origins="*")

# Configuración del juego
GRID_SIZE = 10  # Tamaño del arreglo 2D
grid = [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
PHASES = ["Amanecer", "Día", "Atardecer", "Anochecer", "Noche"]
PHASE_DURATION = 2  # Duración de cada fase en segundos

# Función para actualizar el arreglo y emitir cambios
def phase_loop():
    while True:
        for phase in PHASES:
            # Seleccionar celda aleatoria para incrementar
            row = random.randint(0, GRID_SIZE - 1)
            col = random.randint(0, GRID_SIZE - 1)
            grid[row][col] += 1

            print(f"[BACKEND] Fase: {phase} | Celda [{row}][{col}] = {grid[row][col]}", flush=True)

            # Enviar actualización al frontend
            socketio.emit('grid_update', {
                'grid': grid,
                'phase': phase
            })

            # Esperar 2 segundos usando el sleep compatible con SocketIO
            socketio.sleep(PHASE_DURATION)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    # Iniciar el bucle de fases usando el manejador de tareas de SocketIO
    socketio.start_background_task(phase_loop)
    socketio.run(app, host='0.0.0.0', port=5000)
