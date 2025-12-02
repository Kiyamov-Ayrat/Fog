# generate.py — АБСОЛЮТНО ФИНАЛЬНАЯ ВЕРСИЯ (все Fog строго в зонах!)
import numpy as np
from config import *


def generate_point_in_circle(center, radius):
    angle = np.random.uniform(0, 2 * np.pi)
    r = radius * np.sqrt(np.random.uniform(0, 1))
    return center + np.array([r * np.cos(angle), r * np.sin(angle)])


def generate_infrastructure():
    # 1. Коммутаторы
    switches_pos = np.random.uniform(120, SIDE - 120, (NUM_SWITCHES, 2))
    switches = []
    sensors_all = []
    users_all = []

    for i, pos in enumerate(switches_pos):
        n_sensors = np.random.randint(*NUM_SENSORS_PER_ZONE)
        n_users = np.random.randint(*NUM_USERS_PER_ZONE)

        sensors = [generate_point_in_circle(pos, RADIUS_ZONE) for _ in range(n_sensors)]
        users = [generate_point_in_circle(pos, RADIUS_ZONE) for _ in range(n_users)]

        load_bits = n_sensors * DATA_RATE_PER_SENSOR * 1e6 * COLLECTION_PERIOD
        load_gb = load_bits / (8 * 1024 ** 3)

        switches.append({
            "id": i,
            "pos": pos,
            "load_gb": round(load_gb, 3),
            "n_sensors": n_sensors,
            "n_users": n_users
        })
        sensors_all.extend(sensors)
        users_all.extend(users)

    # 2. Маршрутизатор
    router_pos = np.array([SIDE / 2, SIDE / 2])

    # 3. FOG-УСТРОЙСТВА — ТОЛЬКО ВНУТРИ ЗОН 50 м!
    fog_devices = []
    MIN_DIST_FOG = 40  # минимальное расстояние между Fog

    # Все зоны обслуживания — это наши "острова", где можно ставить Fog
    zones_centers = [sw["pos"] for sw in switches]

    placed = 0
    attempts = 0
    max_attempts = 10000

    while placed < NUM_FOG and attempts < max_attempts:
        attempts += 1

        # Выбираем случайную зону
        center = zones_centers[np.random.randint(len(zones_centers))]

        # Генерируем точку строго внутри 50-метрового круга
        candidate = generate_point_in_circle(center, RADIUS_ZONE * 0.95)

        # Проверяем, что не слишком близко к другим Fog
        if all(np.linalg.norm(candidate - f["pos"]) >= MIN_DIST_FOG for f in fog_devices):
            storage = np.random.choice(STORAGE_CAPACITIES)
            fog_type = FOG_TYPES[placed % len(FOG_TYPES)]
            proc = fog_type["cores"] * fog_type["freq"]

            fog_devices.append({
                "id": placed,
                "pos": candidate,
                "storage_initial": storage,
                "storage_left": storage,
                "proc_ghz": proc
            })
            placed += 1
            attempts = 0  # сброс при успехе

    print(f"УСПЕШНО размещено {len(fog_devices)} Fog-устройств (все строго в зонах обслуживания)")

    return {
        "switches": switches,
        "fog_devices": fog_devices,
        "router_pos": router_pos,
        "sensors": np.array(sensors_all),
        "users": np.array(users_all),
        "area_side": SIDE
    }