# game/manager.py
import random

MAX_ENTITIES = 10
entities = [
    {
        "name": f"Entidad {i}",
        "x": random.randint(0, 100),
        "y": random.randint(0, 100),
        "vision": []  # Nueva propiedad para líneas de visión
    }
    for i in range(MAX_ENTITIES)
]

def update_entities(canvas_width, canvas_height):
    for entity in entities:
        entity["vision"] = calculate_vision_lines(
            entity["x"], entity["y"], canvas_width, canvas_height
        )
    return entities

def calculate_vision_lines(x, y, canvas_width, canvas_height):
    directions = [
        ("Norte", -100, -100),  # Diagonal arriba-izquierda
        ("Noreste", 100, -100),  # Diagonal arriba-derecha
        ("Este", 100, 0),       # Derecha
        ("Sureste", 100, 100),  # Diagonal abajo-derecha
        ("Sur", 0, 100),        # Abajo
        ("Suroeste", -100, 100),# Diagonal abajo-izquierda
        ("Oeste", -100, 0),     # Izquierda
        ("Noroeste", -100, -100) # Diagonal arriba-izquierda (redundante pero explícito)
    ]
    vision_lines = []
    for name, dx, dy in directions:
        end_x = x + dx
        end_y = y + dy

        # Ajustar límites del canvas
        end_x = max(0, min(100, end_x))
        end_y = max(0, min(100, end_y))

        vision_lines.append({
            "start": (x, y),
            "end": (end_x, end_y)
        })
    return vision_lines
