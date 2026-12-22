"""Локальный макет дашборда (не скриншот DataLens)."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from load_data import load_data, ROOT
from analysis import mean_by_group, mean, fuel_consumption


def main():
    cars = load_data()
    origins = mean_by_group(cars, 'origin')
    years = mean_by_group(cars, 'year')
    names = sorted(origins)
    counts = [sum(car['origin'] == name for car in cars) for name in names]
    colors = ['#64748b', '#2563eb', '#0d9488']
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    fig.patch.set_facecolor('#f1f5f9')
    fig.suptitle('AUTO MPG  |  Локальный макет дашборда', fontsize=20, fontweight='bold', y=0.98)
    fig.text(0.5, 0.925, '398 автомобилей • 1970–1982 • Все регионы и цилиндры', ha='center', color='#475569')
    ax = axes[0, 0]
    bars = ax.bar(names, [origins[name] for name in names], color=colors)
    ax.bar_label(bars, fmt='%.2f', padding=3)
    ax.set_ylim(0, 36)
    ax.set_title('Средняя экономичность по регионам')
    ax.set_ylabel('MPG')
    ax = axes[0, 1]
    x = sorted(years)
    ax.plot(x, [years[year] for year in x], color='#2563eb', marker='o')
    ax.set_xticks(x[::2])
    ax.set_title('Средняя экономичность по годам')
    ax.set_ylabel('MPG')
    ax.set_xlabel('Год')
    ax.grid(axis='y', alpha=.2)
    ax = axes[1, 0]
    ax.pie(counts, labels=names, autopct='%.1f%%', colors=colors,
           startangle=90, textprops={'fontsize': 10})
    ax.set_title('Доля записей по регионам')
    ax = axes[1, 1]
    ax.axis('off')
    rows = []
    for name, count in zip(names, counts):
        group = [car for car in cars if car['origin'] == name]
        rows.append([name, count, f'{origins[name]:.2f}', f'{mean(fuel_consumption(group)):.2f}'])
    table = ax.table(cellText=rows, colLabels=['Регион', 'Количество', 'MPG', 'л/100 км'],
                     cellLoc='center', loc='center')
    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1, 2)
    for (r, c), cell in table.get_celld().items():
        cell.set_edgecolor('#cbd5e1')
        cell.set_facecolor('#e2e8f0' if r == 0 else 'white')
    ax.set_title('Сравнение регионов')
    fig.text(.5, .025, 'Предварительный вид на реальных данных • не является опубликованным дашбордом DataLens', ha='center', color='#64748b', fontsize=10)
    fig.tight_layout(rect=(0.03, .06, .97, .90))
    fig.savefig(ROOT / 'dashboard' / 'preview.png', dpi=140)
    plt.close(fig)


if __name__ == '__main__':
    main()
