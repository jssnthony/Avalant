from flask import Flask, render_template
from flask_socketio import SocketIO
from game.phases import phase_loop
import random
import time

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    # Iniciar el bucle de fases usando el manejador de tareas de SocketIO
    socketio.start_background_task(phase_loop, socketio)
    socketio.run(app, host='0.0.0.0', port=5000)
