# main.py
from generate import generate_infrastructure
from calculations import assign_fogs
from visualization import plot

print("Генерация инфраструктуры...")
data = generate_infrastructure()

print("Назначение Fog-устройств...")
assignments = assign_fogs(data["switches"], data["fogs"], data["router"])

print("\n" + "="*70)
print("           РЕЗУЛЬТАТЫ РАЗМЕЩЕНИЯ")
print("="*70)
for a in assignments:
    print(f"S{a['switch']} ({a['load']} ГБ) → F{a['fog']} | Задержка: {a['delay']} с | Расст.: {a['dist']} м")

plot(data)
print("\nГотово! Карта сохранена: microdistrict.png")