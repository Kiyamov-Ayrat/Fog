# forell.py — РЕАЛИЗАЦИЯ АЛГОРИТМА FORELL (дополнительное задание 1)
import numpy as np
import matplotlib.pyplot as plt


def distance(p1, p2):
    """Евклидово расстояние между точками"""
    return np.linalg.norm(np.array(p1) - np.array(p2))


def calculate_center_of_mass(points):
    """Вычисление центра масс множества точек"""
    return np.mean(points, axis=0)


def forell_clustering(objects, radius, max_iterations=100, tolerance=1e-3):
    """
    Алгоритм FORELL для кластеризации

    Параметры:
    - objects: массив координат объектов [[x1,y1], [x2,y2], ...]
    - radius: радиус кластера R
    - max_iterations: максимальное число итераций
    - tolerance: порог для определения сходимости

    Возвращает:
    - clusters: список кластеров (каждый кластер = список индексов точек)
    - centers: список центров кластеров
    - history: история перемещения центров (для визуализации)
    """
    objects = np.array(objects)
    n = len(objects)

    # Список назначенных объектов
    assigned = set()
    clusters = []
    centers = []
    history = []  # для визуализации процесса

    iteration_count = 0

    while len(assigned) < n and iteration_count < max_iterations:
        # Выбираем случайную неназначенную точку как начальный центр
        unassigned = [i for i in range(n) if i not in assigned]
        if not unassigned:
            break

        # Начальный центр — случайная неназначенная точка
        initial_idx = np.random.choice(unassigned)
        current_center = objects[initial_idx].copy()

        cluster_history = [current_center.copy()]
        converged = False
        local_iterations = 0

        # Итерации до сходимости центра
        while not converged and local_iterations < max_iterations:
            # Находим все точки в радиусе R от текущего центра
            points_in_radius = []
            indices_in_radius = []

            for i, obj in enumerate(objects):
                if i not in assigned:
                    if distance(obj, current_center) <= radius:
                        points_in_radius.append(obj)
                        indices_in_radius.append(i)

            if len(points_in_radius) == 0:
                # Нет точек в радиусе — пропускаем
                break

            # Вычисляем новый центр масс
            new_center = calculate_center_of_mass(points_in_radius)
            cluster_history.append(new_center.copy())

            # Проверка сходимости
            if distance(new_center, current_center) < tolerance:
                converged = True

                # Назначаем точки в кластер
                for idx in indices_in_radius:
                    assigned.add(idx)

                clusters.append(indices_in_radius)
                centers.append(new_center)
                history.append(cluster_history)
            else:
                current_center = new_center
                local_iterations += 1

        iteration_count += 1

    # Назначаем оставшиеся точки к ближайшим центрам
    unassigned_final = [i for i in range(n) if i not in assigned]
    for idx in unassigned_final:
        if len(centers) > 0:
            # Находим ближайший центр
            distances = [distance(objects[idx], c) for c in centers]
            closest_cluster = np.argmin(distances)
            clusters[closest_cluster].append(idx)

    return clusters, centers, history


def visualize_forell(objects, clusters, centers, history, radius, area_side=316):
    """Визуализация результатов алгоритма FORELL"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))

    colors = plt.cm.tab10(np.linspace(0, 1, len(clusters)))

    # === ЛЕВЫЙ ГРАФИК: Процесс кластеризации ===
    ax1.set_title("Процесс работы алгоритма FORELL\n(траектории центров масс)", fontsize=13, weight='bold')

    # Все объекты
    objects_array = np.array(objects)
    ax1.scatter(objects_array[:, 0], objects_array[:, 1],
                c='lightgray', s=50, alpha=0.5, label='Объекты')

    # Траектории центров
    for i, traj in enumerate(history):
        traj = np.array(traj)
        ax1.plot(traj[:, 0], traj[:, 1], 'o-',
                 color=colors[i], linewidth=2, markersize=8, alpha=0.7,
                 label=f'Центр {i + 1}')

        # Начальная точка
        ax1.scatter(traj[0, 0], traj[0, 1],
                    c=colors[i], s=200, marker='X', edgecolors='black',
                    linewidth=2, zorder=5)

    ax1.set_xlim(0, area_side)
    ax1.set_ylim(0, area_side)
    ax1.set_xlabel("X, м")
    ax1.set_ylabel("Y, м")
    ax1.legend(loc='upper right', fontsize=9)
    ax1.grid(True, alpha=0.3)
    ax1.set_aspect('equal')

    # === ПРАВЫЙ ГРАФИК: Итоговая кластеризация ===
    ax2.set_title(f"Результат кластеризации\n(радиус R = {radius} м)", fontsize=13, weight='bold')

    # Кластеры
    for i, (cluster_indices, center) in enumerate(zip(clusters, centers)):
        cluster_points = objects_array[cluster_indices]
        ax2.scatter(cluster_points[:, 0], cluster_points[:, 1],
                    c=[colors[i]], s=80, alpha=0.7,
                    label=f'Кластер {i + 1} ({len(cluster_indices)} точек)')

        # Центр кластера
        ax2.scatter(center[0], center[1],
                    c=[colors[i]], s=400, marker='*',
                    edgecolors='black', linewidth=2, zorder=5)

        # Окружность радиуса R
        circle = plt.Circle(center, radius, color=colors[i],
                            fill=False, linestyle='--', linewidth=2, alpha=0.5)
        ax2.add_patch(circle)

    ax2.set_xlim(0, area_side)
    ax2.set_ylim(0, area_side)
    ax2.set_xlabel("X, м")
    ax2.set_ylabel("Y, м")
    ax2.legend(loc='upper right', fontsize=9)
    ax2.grid(True, alpha=0.3)
    ax2.set_aspect('equal')

    plt.tight_layout()
    plt.savefig("results/forell_clustering.png", dpi=200, bbox_inches='tight')
    print("  → Визуализация FORELL сохранена в results/forell_clustering.png")
    plt.close()


def apply_forell_to_switches(data, radius=50):
    """
    Применение алгоритма FORELL для определения оптимального
    размещения коммутаторов на основе датчиков и пользователей
    """
    # Объединяем датчики и пользователей как объекты для кластеризации
    all_devices = np.vstack([data["sensors"], data["users"]])

    print("\n" + "=" * 70)
    print("ДОПОЛНИТЕЛЬНОЕ ЗАДАНИЕ 1: АЛГОРИТМ FORELL")
    print("=" * 70)
    print(f"\nВсего объектов для кластеризации: {len(all_devices)}")
    print(f"Радиус кластера R: {radius} м")
    print("\nЗапуск алгоритма FORELL...")

    clusters, centers, history = forell_clustering(all_devices, radius)

    print(f"\n✓ Найдено {len(clusters)} кластеров")
    print("\nСтатистика кластеров:")
    for i, (cluster, center) in enumerate(zip(clusters, centers)):
        print(f"  Кластер {i + 1}: {len(cluster)} объектов, центр в ({center[0]:.1f}, {center[1]:.1f})")

    # Визуализация
    visualize_forell(all_devices, clusters, centers, history, radius, data["area_side"])

    return {
        "clusters": clusters,
        "centers": centers,
        "history": history,
        "recommended_switch_positions": centers
    }


# Пример использования (можно вызвать из main.py):
if __name__ == "__main__":
    from generate import generate_infrastructure

    print("Генерация инфраструктуры для тестирования FORELL...")
    data = generate_infrastructure()

    result = apply_forell_to_switches(data, radius=50)

    print("\n✓ Рекомендуемые позиции коммутаторов:")
    for i, pos in enumerate(result["recommended_switch_positions"]):
        print(f"  Коммутатор {i + 1}: ({pos[0]:.1f}, {pos[1]:.1f})")