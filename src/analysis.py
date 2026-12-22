from load_data import load_data, ROOT


def mean(values):
    return sum(values) / len(values)


def mean_by_group(cars, key):
    groups = {}
    for car in cars:
        group = car[key]
        if group not in groups:
            groups[group] = []
        groups[group].append(car['mpg'])
    return {group: mean(values) for group, values in groups.items()}


def fuel_consumption(cars):
    return [235.214583 / car['mpg'] for car in cars]


def make_answers(cars):
    mpg = [car['mpg'] for car in cars]
    origins = mean_by_group(cars, 'origin')
    years = mean_by_group(cars, 'year')
    leader = max(origins, key=origins.get)
    lines = [
        f'Строк в файле: {len(cars)}',
        f'Средняя экономичность: {mean(mpg):.2f} миль/галлон',
        f'Лидер по средней экономичности: {leader} ({origins[leader]:.2f} миль/галлон)',
        '',
        'Средняя экономичность по регионам:'
    ]
    for origin in sorted(origins):
        lines.append(f'{origin}: {origins[origin]:.2f} миль/галлон')
    lines.append('\nСредняя экономичность по модельным годам:')
    for year in sorted(years):
        lines.append(f'{year}: {years[year]:.2f} миль/галлон')
    difference = origins['japan'] - origins['usa']
    lines.extend([
        '',
        f'Сравнение Japan и USA: {origins["japan"]:.2f} и {origins["usa"]:.2f} миль/галлон',
        f'Разность средних (Japan - USA): {difference:.2f} миль/галлон',
        f'Средний рассчитанный расход: {mean(fuel_consumption(cars)):.2f} л/100 км'
    ])
    return lines
