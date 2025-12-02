# config.py — 100% РАБОЧАЯ ВЕРСИЯ (ОБЯЗАТЕЛЬНО ЗАМЕНИ!)
import numpy as np

SEED = 42
np.random.seed(SEED)

# Размеры
SIDE = 316  # метров (примерно 1000×1000 м²)

# Количество
NUM_SWITCHES = 4
NUM_FOG = 9
RADIUS_ZONE = 50

NUM_SENSORS_PER_ZONE = (10, 16)
NUM_USERS_PER_ZONE = (10, 31)

# Данные
DATA_RATE_PER_SENSOR = 54        # Мбит/с
COLLECTION_PERIOD = 3600         # секунд (1 час)

# Хранилище
STORAGE_CAPACITIES = [8, 16, 32]

# Типы Fog
FOG_TYPES = [
    {"cores": 4, "freq": 1.2}, {"cores": 1, "freq": 1.0},
    {"cores": 4, "freq": 1.4}, {"cores": 4, "freq": 1.4},
    {"cores": 4, "freq": 1.5}, {"cores": 4, "freq": 1.5},
]

# === КРИТИЧЕСКИ ВАЖНЫЕ ПАРАМЕТРЫ ===
BANDWIDTH = 20          # МГц
P_TX_DBM = 15           # ← 15 дБм (типично для Wi-Fi)
P_TX = 10**(P_TX_DBM / 10) * 0.001   # Вт → 0.0316 Вт (правильно!)
H0 = 1000
NOISE_POWER = 1e-10     # Вт (было 10 — это в 10⁹ раз больше!)
C_LIGHT = 3e8

PROP_COEFF_OPTIC = 0.69
PROP_COEFF_WIRELESS = 1.0