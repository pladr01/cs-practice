import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from load_data import ROOT


def save_graph(fig, name):
    path = ROOT / 'charts'
    path.mkdir(exist_ok=True)
    fig.tight_layout()
    fig.savefig(path / name, dpi=160, bbox_inches='tight')
    plt.close(fig)


def line_chart(years):
    x = sorted(years)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(x, [years[year] for year in x], marker='o', color='#2563eb')
    ax.set_title('Средняя экономичность по модельным годам')
    ax.set_xlabel('Модельный год')
    ax.set_ylabel('Миль/галлон (MPG)')
    ax.set_xticks(x[::2])
    ax.grid(axis='y', alpha=0.25)
    save_graph(fig, 'by_year.png')


def bar_chart(origins):
    x = sorted(origins)
    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(x, [origins[origin] for origin in x], color='#2563eb')
    ax.bar_label(bars, fmt='%.2f', padding=3)
    ax.set_ylim(0, max(origins.values()) * 1.15)
    ax.set_title('Средняя экономичность по регионам')
    ax.set_xlabel('Регион происхождения')
    ax.set_ylabel('Миль/галлон (MPG)')
    save_graph(fig, 'by_origin.png')


def histogram(cars):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.hist([car['mpg'] for car in cars], bins=12, color='#2563eb', edgecolor='white')
    ax.set_title('Распределение экономичности')
    ax.set_xlabel('Миль/галлон (MPG)')
    ax.set_ylabel('Количество автомобилей')
    save_graph(fig, 'distribution.png')


def scatter_chart(cars):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.scatter([car['weight'] for car in cars], [car['mpg'] for car in cars],
               alpha=0.6, color='#2563eb', s=20)
    ax.set_title('Масса и экономичность автомобилей')
    ax.set_xlabel('Масса, фунты')
    ax.set_ylabel('Миль/галлон (MPG)')
    ax.grid(alpha=0.2)
    save_graph(fig, 'weight_vs_mpg.png')
