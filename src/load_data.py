import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def load_data():
    cars = []
    with open(ROOT / 'data' / 'source.csv', encoding='utf-8', newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            car = {
                'name': row['name'],
                'origin': row['origin'],
                'year': 1900 + int(row['model_year']),
                'mpg': float(row['mpg']),
                'weight': float(row['weight']),
                'cylinders': int(row['cylinders'])
            }
            cars.append(car)
    return cars
