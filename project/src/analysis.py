import os
import numpy as np
import matplotlib
matplotlib.use("Agg") 
import matplotlib.pyplot as plt

from load_data import load_tracks

def total_rows(rows):
    return len(rows)

def mean_value(rows, field):
    return sum(r[field] for r in rows) / len(rows)

def sum_by_category(rows, field, cat="genre"):
    """Сумма/среднее по категориям -> словарь {категория: значение}."""
    groups = {}
    for r in rows:
        groups.setdefault(r[cat], []).append(r[field])
    return {k: sum(v) for k, v in groups.items()}

def mean_by_category(rows, field, cat="genre"):
    groups = {}
    for r in rows:
        groups.setdefault(r[cat], []).append(r[field])
    return {k: sum(v) / len(v) for k, v in groups.items()}

def mean_by_year(rows, field="energy"):
    groups = {}
    for r in rows:
        groups.setdefault(r["release_year"], []).append(r[field])
    return {y: sum(v) / len(v) for y, v in sorted(groups.items())}

def compare_groups(rows, field, cat, g1, g2):
    """Сравнение двух жанров (например, pop vs rock)."""
    a = mean_by_category(rows, field, cat)
    return a.get(g1), a.get(g2)

def derived_metric(rows):
    """Число, которого нет в CSV: длительность в минутах."""
    minutes = [r["duration_ms"] / 60000 for r in rows]
    return sum(minutes) / len(minutes)


def numpy_block(rows):
    values = np.array([r["danceability"] for r in rows])
    print("Форма массива danceability:", values.shape)
    print("Среднее:", values.mean(), "Максимум:", values.max())

    above_average = values[values > values.mean()]
    print("Значений выше среднего:", len(above_average))

    #таблица из двух столбцов: danceability и energy
    table = np.array([[r["danceability"], r["energy"]] for r in rows])
    print("Форма таблицы:", table.shape)
    print("Первые 3 строки, 2 столбца:\n", table[:3, :2])

    return values, table


def make_charts(rows, values, table, charts_dir="charts"):
    os.makedirs(charts_dir, exist_ok=True)

    #средняя энергичность по годам
    by_year = mean_by_year(rows, "energy")
    years = list(by_year.keys())
    energies = list(by_year.values())
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(years, energies, marker="o")
    ax.set_title("Средняя энергичность треков по годам")
    ax.set_xlabel("Год выпуска")
    ax.set_ylabel("Средняя энергичность")
    ax.grid(True)
    fig.savefig(f"{charts_dir}/by_year.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    #средняя танцевальность по жанрам
    by_genre = mean_by_category(rows, "danceability", "genre")
    genres = list(by_genre.keys())
    dance = list(by_genre.values())
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(genres, dance)
    ax.set_title("Средняя танцевальность треков по жанрам")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Средняя танцевальность")
    ax.set_ylim(0, max(dance) * 1.1)  # ось с нуля
    fig.savefig(f"{charts_dir}/by_genre.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    #распределение танцевальности
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(values, bins=20, edgecolor="black")
    ax.set_title("Распределение танцевальности треков")
    ax.set_xlabel("Танцевальность")
    ax.set_ylabel("Количество треков")
    fig.savefig(f"{charts_dir}/danceability_hist.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    #danceability vs energy
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.scatter(table[:, 0], table[:, 1], alpha=0.3, s=10)
    ax.set_title("Связь танцевальности и энергичности треков")
    ax.set_xlabel("Танцевальность")
    ax.set_ylabel("Энергичность")
    fig.savefig(f"{charts_dir}/scatter_dance_energy.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

def main():
    rows = load_tracks("data/spotify_tracks.csv")

    n = total_rows(rows)
    avg_dance = mean_value(rows, "danceability")
    by_genre_sum = sum_by_category(rows, "danceability", "genre")
    top_genre = max(by_genre_sum, key=by_genre_sum.get)
    by_year = mean_by_year(rows, "energy")
    max_year = max(by_year, key=by_year.get)
    pop_dance, rock_dance = compare_groups(rows, "danceability", "genre", "pop", "rock")
    avg_minutes = derived_metric(rows)

    lines = [
        f"Строк в файле: {n}",
        f"Средняя танцевальность: {avg_dance:.3f}",
        f"Жанр с наибольшей суммой танцевальности: {top_genre}",
        f"Год с максимальной средней энергичностью: {max_year} ({by_year[max_year]:.3f})",
        f"Средняя танцевальность pop: {pop_dance:.3f}; rock: {rock_dance:.3f}",
        f"Средняя длительность трека: {avg_minutes:.2f} мин (посчитано как duration_ms / 60000)",
    ]
    text = "\n".join(lines)
    print(text)

    os.makedirs("results", exist_ok=True)
    with open("results/answers.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")

    values, table = numpy_block(rows)
    make_charts(rows, values, table)

if __name__ == "__main__":
    main()