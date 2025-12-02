# main.py — ФИНАЛЬНАЯ РАБОЧАЯ ВЕРСИЯ
import os
from generate import generate_infrastructure
from calculations import assign_fog_devices
from visualization import plot_microdistrict

os.makedirs("results", exist_ok=True)

print("Генерация инфраструктуры...")
data = generate_infrastructure()

print("Расчёт назначений Fog-устройств...")
# ← Теперь возвращается ТОЛЬКО assignments (1 значение)
assignments = assign_fog_devices(
    data["switches"],
    data["fog_devices"],
    data["router_pos"]
)

print("\n=== РЕЗУЛЬТАТ НАЗНАЧЕНИЯ ===")
for a in assignments:
    print(f"Коммутатор S{a['switch_id']} ({a['load_gb']} ГБ) → "
          f"Fog F{a['fog_id']} | Задержка: {a['delay_sec']} с | "
          f"Расстояние: {a['distance_m']} м")

# Сохраняем карту (пока без стрелок — добавим в следующем шаге)
plot_microdistrict(data)
print("\nГотово! Карта сохранена в results/microdistrict.png")