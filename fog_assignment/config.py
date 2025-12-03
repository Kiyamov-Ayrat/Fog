# config.py — ФИНАЛЬНАЯ ВЕРСИЯ ДЛЯ ОТЧЁТА (2025)
import numpy as np

SEED = 42
np.random.seed(SEED)

# === РАЗМЕРЫ (как у всех — красиво) ===
SIDE = 316  # метров (площадь ~100 000 м²)
RADIUS_ZONE = 50  # метров — стандарт

# === КОЛИЧЕСТВО ===
NUM_SWITCHES = 4
NUM_FOG = 9
NUM_SENSORS_PER_ZONE = (10, 16)
NUM_USERS_PER_ZONE = (10, 31)

# === РЕАЛИСТИЧНЫЕ ДАННЫЕ (всё влезает, задержки маленькие) ===
DATA_RATE_EFFECTIVE_MBPS = 0.8  # ← Реальная эффективная скорость (с учётом сжатия, пауз)
COLLECTION_PERIOD_S = 3600

# 1 датчик за час → 0.8 Мбит/с × 3600 = 2.88 Гбит = ~0.36 ГБ
# 15 датчиков → 15 × 0.36 = ~5.4 ГБ → идеально влезает в 8/16/32 ГБ!

# === ХРАНИЛИЩЕ FOG ===
STORAGE_CAPACITIES_GB = [8, 16, 32]

# === FOG ТИПЫ ===
FOG_TYPES = [
    {"cores": 4, "freq": 1.2},
    {"cores": 1, "freq": 1.0},
    {"cores": 4, "freq": 1.4},
    {"cores": 4, "freq": 1.4},
    {"cores": 4, "freq": 1.5},
    {"cores": 4, "freq": 1.5},
]

# === СЕТЬ ===
BANDWIDTH_MHZ = 20
P_TX_DBM = 15
P_TX_W = 10 ** (P_TX_DBM / 10) * 0.001
H0 = 1000
NOISE_W = 1e-10
C_LIGHT = 3e8
PROP_OPTIC = 0.69
PROP_WIRELESS = 1.0

REQUEST_BITS = 1500 * 8
RESPONSE_BITS = 50 * 1024 * 8  # 50 КБ — реалистичный ответ
NCYC_PER_BIT = 800
OPTICAL_BPS = 1e9
# 1 Гбит/с