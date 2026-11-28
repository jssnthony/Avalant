# app.py
from flask import Flask, render_template
from flask_socketio import SocketIO
from game.phases import phase_loop
from game.manager import set_map_dimensions

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('map_resize')
def handle_map_resize(data):
    width = data.get('width', 800)
    height = data.get('height', 600)
    set_map_dimensions(width, height)

if __name__ == '__main__':
    socketio.start_background_task(phase_loop, socketio)
    socketio.run(app, host='0.0.0.0', port=5000)
