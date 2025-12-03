# generate.py
import numpy as np
from config import *

def point_in_circle(center, r):
    angle = np.random.uniform(0, 2*np.pi)
    dist = r * np.sqrt(np.random.uniform(0, 1))
    return center + dist * np.array([np.cos(angle), np.sin(angle)])

def generate_infrastructure():
    switches = []
    sensors = []
    users = []

    # Коммутаторы в центре зон
    centers = np.random.uniform(60, SIDE-60, (NUM_SWITCHES, 2))

    for i, center in enumerate(centers):
        n_sens = np.random.randint(*NUM_SENSORS_PER_ZONE)
        n_users = np.random.randint(*NUM_USERS_PER_ZONE)

        for _ in range(n_sens):
            sensors.append(point_in_circle(center, RADIUS_ZONE))
        for _ in range(n_users):
            users.append(point_in_circle(center, RADIUS_ZONE))

        load_gb = n_sens * DATA_RATE_EFFECTIVE_MBPS * COLLECTION_PERIOD_S * 1e6 / (8 * 1024**3)

        switches.append({
            "id": i,
            "pos": center,
            "load_gb": round(load_gb, 2),
            "sensors": n_sens,
            "users": n_users
        })

    router = np.array([158.0, 158.0])

    fogs = []
    fog_per_zone = [2, 2, 3, 2]  # всего 9 штук — красиво распределено

    for zone_idx, count in enumerate(fog_per_zone):
        sw = switches[zone_idx]
        for _ in range(count):
            pos = point_in_circle(sw["pos"], RADIUS_ZONE * 0.7)
            storage = np.random.choice(STORAGE_CAPACITIES_GB)
            proc_idx = len(fogs) % 6
            proc = FOG_TYPES[proc_idx]["cores"] * FOG_TYPES[proc_idx]["freq"]
            fogs.append({
                "id": len(fogs),
                "pos": pos,
                "storage": storage,
                "storage_left": storage,
                "proc_ghz": proc
            })

    return {
        "switches": switches,
        "fogs": fogs,
        "router": router,
        "sensors": np.array(sensors),
        "users": np.array(users),
        "side": SIDE
    }