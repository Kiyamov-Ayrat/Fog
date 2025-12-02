import matplotlib.pyplot as plt


def plot_microdistrict(data):
    fig, ax = plt.subplots(1, 1, figsize=(12, 10))

    # Зоны обслуживания
    for sw in data["switches"]:
        circle = plt.Circle(sw["pos"], 50, color='blue', alpha=0.1, label="Зона 50 м")
        ax.add_patch(circle)

    # Объекты
    ax.scatter(data["sensors"][:, 0], data["sensors"][:, 1],
               c='green', s=15, label='Датчики', alpha=0.7)
    ax.scatter(data["users"][:, 0], data["users"][:, 1],
               c='gray', s=10, label='Пользователи', alpha=0.6)

    # Коммутаторы
    sw_x = [s["pos"][0] for s in data["switches"]]
    sw_y = [s["pos"][1] for s in data["switches"]]
    ax.scatter(sw_x, sw_y, c='red', s=200, marker='s', label='Коммутаторы', edgecolors='black')
    for s in data["switches"]:
        ax.text(s["pos"][0] + 10, s["pos"][1] + 10, f'S{s["id"]}\n{s["load_gb"]} ГБ',
                fontsize=9, weight='bold')

    # Fog-устройства
    fog_x = [f["pos"][0] for f in data["fog_devices"]]
    fog_y = [f["pos"][1] for f in data["fog_devices"]]
    ax.scatter(fog_x, fog_y, c='orange', s=250, marker='D', label='Fog-устройства', edgecolors='black')
    for f in data["fog_devices"]:
        ax.text(f["pos"][0] + 10, f["pos"][1], f'F{f["id"]}\n{f["storage_initial"]} ГБ',
                fontsize=9, weight='bold')

    # Маршрутизатор
    ax.scatter(data["router_pos"][0], data["router_pos"][1], c='purple', s=400,
               marker='*', label='Маршрутизатор', edgecolors='black')

    ax.set_xlim(0, data["area_side"])
    ax.set_ylim(0, data["area_side"])
    ax.set_aspect('equal')
    ax.set_title("Микрорайон: размещение коммутаторов и Fog-устройств\n(запуск с seed=42)", fontsize=14)
    ax.legend(loc='upper left')
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("results/microdistrict.png", dpi=200)
    plt.show()