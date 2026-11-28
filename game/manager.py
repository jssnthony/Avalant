# game/manager.py
import random

UNIT_SIZE = 5  # Cada unidad mide 5x5 píxeles
MAX_ENTITIES = 10

# Dimensiones iniciales por defecto (se actualizan desde el frontend)
map_state = {
    "pixel_width": 800,
    "pixel_height": 600,
    "units_x": 800 // UNIT_SIZE,
    "units_y": 600 // UNIT_SIZE
}

def get_unit_center(unit_x, unit_y):
    """Devuelve el centro exacto en píxeles de una unidad (ej. unidad 0 -> 2.5px)"""
    center_x = (unit_x * UNIT_SIZE) + (UNIT_SIZE / 2)
    center_y = (unit_y * UNIT_SIZE) + (UNIT_SIZE / 2)
    return center_x, center_y

def move_entity_to_random_unit(entity):
    """Asigna una unidad al azar dentro del mapa y calcula su centro exacto"""
    ux = random.randint(0, max(0, map_state["units_x"] - 1))
    uy = random.randint(0, max(0, map_state["units_y"] - 1))
    cx, cy = get_unit_center(ux, uy)

    entity["unit_x"] = ux
    entity["unit_y"] = uy
    entity["x"] = cx
    entity["y"] = cy
    entity["vision"] = calculate_vision_lines(cx, cy)

def set_map_dimensions(pixel_width, pixel_height):
    """Divide el canvas en unidades de 5x5 y reubica las entidades dentro del nuevo límite"""
    map_state["pixel_width"] = pixel_width
    map_state["pixel_height"] = pixel_height
    map_state["units_x"] = max(1, pixel_width // UNIT_SIZE)
    map_state["units_y"] = max(1, pixel_height // UNIT_SIZE)

    print(f"[MAPA] Canvas: {pixel_width}x{pixel_height}px -> Unidades: {map_state['units_x']}x{map_state['units_y']}", flush=True)

    # Asegurar que todas las entidades queden dentro de las nuevas unidades
    for entity in entities:
        if entity["unit_x"] >= map_state["units_x"] or entity["unit_y"] >= map_state["units_y"]:
            move_entity_to_random_unit(entity)
        else:
            entity["vision"] = calculate_vision_lines(entity["x"], entity["y"])

def calculate_vision_lines(x, y):
    """Calcula las 8 líneas de visión partiendo desde el centro (x, y) de la entidad"""
    vision_range = 20 * UNIT_SIZE  # Alcance de visión: 20 unidades (100 píxeles)
    directions = [
        ("Norte", 0, -vision_range),
        ("Noreste", vision_range, -vision_range),
        ("Este", vision_range, 0),
        ("Sureste", vision_range, vision_range),
        ("Sur", 0, vision_range),
        ("Suroeste", -vision_range, vision_range),
        ("Oeste", -vision_range, 0),
        ("Noroeste", -vision_range, -vision_range)
    ]
    vision_lines = []
    max_x = map_state["units_x"] * UNIT_SIZE
    max_y = map_state["units_y"] * UNIT_SIZE

    for name, dx, dy in directions:
        end_x = max(0, min(max_x, x + dx))
        end_y = max(0, min(max_y, y + dy))
        vision_lines.append({
            "start": (x, y),
            "end": (end_x, end_y)
        })
    return vision_lines

# Inicializar entidades en el centro de unidades aleatorias
entities = []
for i in range(MAX_ENTITIES):
    ent = {"name": f"Entidad {i}", "unit_x": 0, "unit_y": 0, "x": 0, "y": 0, "vision": []}
    move_entity_to_random_unit(ent)
    entities.append(ent)
