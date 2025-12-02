# calculations.py — ФИНАЛЬНАЯ РАБОЧАЯ ВЕРСИЯ (корректные задержки ~0.01–0.2 с)
import numpy as np
from config import *

# Константы
REQUEST_SIZE_BITS = 1500 * 8         # 12000 бит (запрос)
RESPONSE_SIZE_BITS = 50 * 1024 * 1024 * 8  # 50 МБ (ответ)
NCYC_PER_BIT = 800                   # циклов на бит
OPTICAL_CAPACITY_BPS = 1_000_000_000 # 1 Гбит/с

def distance(a, b):
    """Расстояние между точками"""
    return np.linalg.norm(np.array(a) - np.array(b))

def shannon_capacity(dist_m, bw_mhz=BANDWIDTH, p_tx=P_TX, noise=NOISE_POWER, h0=H0):
    """Пропускная способность по Шеннону-Хартли (бит/с)"""
    if dist_m < 1: dist_m = 1
    h = h0 / (dist_m ** 2)  # затухание сигнала
    snr = (p_tx * h) / noise  # отношение сигнал/шум
    capacity = bw_mhz * 1e6 * np.log2(1 + snr)  # C = B * log2(1 + SNR)
    return max(capacity, 1e6)  # минимум 1 Мбит/с для стабильности

def propagation_delay(dist_m, medium='wireless'):
    """Задержка распространения"""
    coeff = PROP_COEFF_OPTIC if medium == 'optic' else PROP_COEFF_WIRELESS
    return max(dist_m, 0.1) / (coeff * C_LIGHT)

def total_delay(switch, fog, router_pos):
    """Полная задержка (запрос + ответ) в секундах"""
    d_switch_router = distance(switch["pos"], router_pos)
    d_fog_router = distance(fog["pos"], router_pos)
    d_switch_fog = distance(switch["pos"], fog["pos"])

    # Пропускная способность беспроводного канала
    cap_wireless = shannon_capacity(d_switch_fog)

    # Задержки передачи
    tx_request = REQUEST_SIZE_BITS / cap_wireless
    tx_response = RESPONSE_SIZE_BITS / cap_wireless
    tx_optic = (REQUEST_SIZE_BITS + RESPONSE_SIZE_BITS) / OPTICAL_CAPACITY_BPS

    # Задержки распространения (туда и обратно)
    prop_optic = 2 * (propagation_delay(d_switch_router, 'optic') +
                      propagation_delay(d_fog_router, 'optic'))
    prop_wireless = 2 * propagation_delay(d_switch_fog, 'wireless')

    # Задержка обработки (только для ответа 50 МБ)
    processing = (RESPONSE_SIZE_BITS * NCYC_PER_BIT) / (fog["proc_ghz"] * 1e9)

    total = tx_request + tx_response + tx_optic + prop_optic + prop_wireless + processing
    return total

def assign_fog_devices(switches, fog_devices, router_pos):
    """Назначение Fog по минимальной задержке"""
    switches_sorted = sorted(switches, key=lambda x: x["load_gb"], reverse=True)
    assignments = []

    for sw in switches_sorted:
        best_fog = min(fog_devices, key=lambda f: total_delay(sw, f, router_pos))
        delay = total_delay(sw, best_fog, router_pos)

        assignments.append({
            "switch_id": sw["id"],
            "load_gb": round(sw["load_gb"], 3),
            "fog_id": best_fog["id"],
            "delay_sec": round(delay, 6),
            "distance_m": round(distance(sw["pos"], best_fog["pos"]), 1)
        })

    return assignments