# calculations.py
import numpy as np
from config import *

def dist(a, b):
    return np.linalg.norm(np.array(a) - np.array(b))

def capacity(d):
    if d < 1: d = 1
    h = H0 / (d * d)
    snr = P_TX_W * h / NOISE_W
    return BANDWIDTH_MHZ * 1e6 * np.log2(1 + snr)

def delay(sw, fog, router):
    d1 = dist(sw["pos"], router)
    d2 = dist(fog["pos"], router)
    d3 = dist(sw["pos"], fog["pos"])

    c = capacity(d3)
    tx = (REQUEST_BITS + RESPONSE_BITS) / c
    tx_optic = (REQUEST_BITS + RESPONSE_BITS) / OPTICAL_BPS
    prop_optic = 2 * (d1 + d2) / (PROP_OPTIC * C_LIGHT)
    prop_wireless = 2 * d3 / (PROP_WIRELESS * C_LIGHT)
    proc = RESPONSE_BITS * NCYC_PER_BIT / (fog["proc_ghz"] * 1e9)
    return tx + tx_optic + prop_optic + prop_wireless + proc

def assign_fogs(switches, fogs, router):
    switches = sorted(switches, key=lambda x: x["load_gb"], reverse=True)
    result = []

    for sw in switches:
        candidates = [f for f in fogs if f["storage_left"] >= sw["load_gb"]]
        if not candidates:
            print(f"Нет места для S{sw['id']} ({sw['load_gb']} ГБ)")
            continue
        best = min(candidates, key=lambda f: delay(sw, f, router))
        best["storage_left"] -= sw["load_gb"]
        result.append({
            "switch": sw["id"],
            "load": sw["load_gb"],
            "fog": best["id"],
            "delay": round(delay(sw, best, router), 4),
            "dist": round(dist(sw["pos"], best["pos"]), 1)
        })
    return result