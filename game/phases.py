# game/phases.py
import time
import random
from .manager import update_entities, entities, calculate_vision_lines

PHASES = ["Amanecer", "Día", "Atardecer", "Anochecer", "Noche"]
PHASE_DURATION = 180  # 3 minutos por fase
TRANSITION_DURATION = 30    # 30 segundos de transición
def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
def interpolate_color(color1, color2, factor):
    factor = max(0.0, min(1.0, factor))
    return tuple(
        round(start + (end - start) * factor)
        for start, end in zip(color1, color2)
    )
PHASE_COLORS = {
    "Amanecer": "#FFD700",  # Dorado
    "Día": "#FFFFFF",  # Blanco
    "Atardecer": "#FFA500",  # Naranja
    "Anochecer": "#4B0082",  # Azul profundo
    "Noche": "#00008B"  # Azul oscuro
}

# Variables para controlar la transición de fases
current_phase = 0
phase_start_time = time.time()

def phase_loop(socketio):
    global current_phase, phase_start_time
    canvas_width = 100  # Valor fijo para cálculo de visión
    canvas_height = 100

    while True:
        current_time = time.time()
        elapsed_time = current_time - phase_start_time

        # Si ya pasó el tiempo de fase y la transición, avanzar a la siguiente fase
        if elapsed_time >= PHASE_DURATION + TRANSITION_DURATION:
            current_phase = (current_phase + 1) % len(PHASES)
            phase_start_time = current_time
            elapsed_time = 0  # <--- Evita el salto en el fotograma del cambio

        # Determinar si estamos en la transición entre fases
        in_transition = elapsed_time >= PHASE_DURATION
        if in_transition:
            transition_progress = (elapsed_time - PHASE_DURATION) / TRANSITION_DURATION
        else:
            transition_progress = 0.0

        # Seleccionar una entidad al azar y actualizar su ubicación
        entity = random.choice(entities)
        entity["x"] = random.randint(0, 100)
        entity["y"] = random.randint(0, 100)
        entity["vision"] = calculate_vision_lines(
            entity["x"], entity["y"], canvas_width, canvas_height
        )

        # Calcular colores para la transición
        current_phase_name = PHASES[current_phase]
        next_phase_name = PHASES[(current_phase + 1) % len(PHASES)]
        current_rgb = hex_to_rgb(PHASE_COLORS[current_phase_name])
        next_rgb = hex_to_rgb(PHASE_COLORS[next_phase_name])

        if in_transition:
            final_rgb = interpolate_color(current_rgb, next_rgb, transition_progress)
        else:
            final_rgb = current_rgb

        color_rgba = f"rgba({final_rgb[0]}, {final_rgb[1]}, {final_rgb[2]}, 0.3)"

        # Enviar actualización al frontend
        socketio.emit('entities_update', {
            'entities': entities,
            'current_phase': current_phase_name,
            'next_phase': next_phase_name,
            'transition_progress': round(transition_progress, 2),
            'color_rgba': color_rgba
        })

        # Actualizar cada 1 segundo (o 0.1 para transiciones ultra suaves)
        socketio.sleep(1)