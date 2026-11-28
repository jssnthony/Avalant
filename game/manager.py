# game/manager.py
import random

MAX_ENTITIES = 10
entities = [
    {"name": f"Entidad {i}", "x": random.randint(0, 100), "y": random.randint(0, 100)}
    for i in range(MAX_ENTITIES)
]

def update_entities():
    return entities
