# visualization.py
import matplotlib.pyplot as plt
from config import RADIUS_ZONE

def plot(data):
    fig, ax = plt.subplots(figsize=(12, 10))

    # Зоны
    for sw in data["switches"]:
        circle = plt.Circle(sw["pos"], RADIUS_ZONE, color='lightblue', alpha=0.2)
        ax.add_patch(circle)

    ax.scatter(data["sensors"][:,0], data["sensors"][:,1], c='green', s=20, label='Датчики')
    ax.scatter(data["users"][:,0], data["users"][:,1], c='gray', s=15, alpha=0.6, label='Пользователи')

    for sw in data["switches"]:
        ax.scatter(*sw["pos"], c='red', s=300, marker='s', edgecolors='black')
        ax.text(sw["pos"][0]+3, sw["pos"][1]+3, f'S{sw["id"]}\n{sw["load_gb"]} ГБ', fontsize=10, weight='bold')

    for f in data["fogs"]:
        ax.scatter(*f["pos"], c='orange', s=400, marker='D', edgecolors='black')
        ax.text(f["pos"][0]+3, f["pos"][1]+3, f'F{f["id"]}\n{f["storage"]} ГБ', fontsize=9)

    ax.scatter(*data["router"], c='purple', s=600, marker='*', edgecolors='black')
    ax.text(data["router"][0]+5, data["router"][1]+5, 'Маршрутизатор', fontsize=12, weight='bold')

    ax.set_xlim(0, data["side"])
    ax.set_ylim(0, data["side"])
    ax.set_aspect('equal')
    ax.set_title("Микрорайон: Fog-вычисления (seed=42)", fontsize=16)
    ax.legend(loc='upper left')
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("microdistrict.png", dpi=300)
    plt.show()