# generate.py — ФИНАЛЬНАЯ ВЕРСИЯ (все Fog внутри/рядом с зонами, исправлено)
import numpy as np
from config import *


def generate_point_in_circle(center, radius):
    """Равномерное распределение внутри круга"""
    angle = np.random.uniform(0, 2 * np.pi)
    r = radius * np.sqrt(np.random.uniform(0, 1))
    x = center[0] + r * np.cos(angle)
    y = center[1] + r * np.sin(angle)
    return np.array([x, y])


def generate_infrastructure():
    # --------------------------------------------------------------
    # 1. Коммутаторы + датчики + пользователи
    # --------------------------------------------------------------
    switches_pos = np.random.uniform(100, SIDE - 100, (NUM_SWITCHES, 2))

    switches = []
    sensors_all = []
    users_all = []

    for i, pos in enumerate(switches_pos):
        n_sensors = np.random.randint(*NUM_SENSORS_PER_ZONE)
        n_users = np.random.randint(*NUM_USERS_PER_ZONE)

        sensors = [generate_point_in_circle(pos, RADIUS_ZONE) for _ in range(n_sensors)]
        users = [generate_point_in_circle(pos, RADIUS_ZONE) for _ in range(n_users)]

        # Правильный расчёт объёма данных (ГБ) за 1 час
        load_bits = n_sensors * DATA_RATE_PER_SENSOR * 1e6 * COLLECTION_PERIOD
        load_gb = load_bits / (8 * 1024 ** 3)  # бит → ГБ
        load_gb = round(load_gb, 3)

        switches.append({
            "id": i,
            "pos": pos,
            "load_gb": load_gb,
            "n_sensors": n_sensors,
            "n_users": n_users
        })
        sensors_all.extend(sensors)
        users_all.extend(users)

    # --------------------------------------------------------------
    # 2. Маршрутизатор (в центре)
    # --------------------------------------------------------------
    router_pos = np.array([SIDE / 2, SIDE / 2])

    # --------------------------------------------------------------
    # 3. Fog-устройства — СТРОГО ВНУТРИ И РЯДОМ С ЗОНАМИ
    # --------------------------------------------------------------
    fog_devices = []
    MIN_DISTANCE_BETWEEN_FOG = 30  # минимальное расстояние между Fog-ами

    # 3.1 Гарантируем по одному Fog-узлу в каждой зоне
    for sw in switches:
        angle = np.random.uniform(0, 2 * np.pi)
        r = np.random.uniform(15, RADIUS_ZONE * 0.85)  # внутри зоны
        offset = np.array([r * np.cos(angle), r * np.sin(angle)])
        pos = sw["pos"] + offset

        storage = np.random.choice(STORAGE_CAPACITIES)
        fog_type = FOG_TYPES[len(fog_devices) % len(FOG_TYPES)]
        proc = fog_type["cores"] * fog_type["freq"]

        fog_devices.append({
            "id": len(fog_devices),
            "pos": pos,
            "storage_initial": storage,
            "storage_left": storage,
            "proc_ghz": proc
        })

    # 3.2 Остальные Fog-узлы — только внутри расширенных зон (до 60 м)
    attempts = 0
    max_attempts = 5000
    while len(fog_devices) < NUM_FOG and attempts < max_attempts:
        attempts += 1

        # Выбираем случайный коммутатор
        sw_idx = np.random.randint(len(switches))
        center = switches[sw_idx]["pos"]
        # Радиус до 60 м (расширение зоны на 10 м для гибкости)
        radius = np.random.uniform(0, RADIUS_ZONE * 1.2)

        candidate = generate_point_in_circle(center, radius)
        candidate = np.clip(candidate, 30, SIDE - 30)

        # Проверка минимального расстояния до уже существующих Fog
        too_close = any(
            np.linalg.norm(candidate - f["pos"]) < MIN_DISTANCE_BETWEEN_FOG
            for f in fog_devices
        )

        if not too_close:
            storage = np.random.choice(STORAGE_CAPACITIES)
            fog_type = FOG_TYPES[len(fog_devices) % len(FOG_TYPES)]
            proc = fog_type["cores"] * fog_type["freq"]

            fog_devices.append({
                "id": len(fog_devices),
                "pos": candidate,
                "storage_initial": storage,
                "storage_left": storage,
                "proc_ghz": proc
            })
            attempts = 0  # сброс счётчика при успехе

    print(f"Размещено Fog-устройств: {len(fog_devices)} из {NUM_FOG}")

    # --------------------------------------------------------------
    # Возвращаем всё
    # --------------------------------------------------------------
    return {
        "switches": switches,
        "fog_devices": fog_devices,
        "router_pos": router_pos,
        "sensors": np.array(sensors_all),
        "users": np.array(users_all),
        "area_side": SIDE
    }