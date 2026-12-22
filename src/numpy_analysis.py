import numpy as np


def numpy_analysis(cars):
    values = np.array([car['mpg'] for car in cars])
    above_average = values[values > values.mean()]

    table = np.array([[car['mpg'], car['weight']] for car in cars])

    return [
        '\nNumPy:',
        f'Форма массива: {values.shape}',
        f'Среднее: {values.mean():.2f}',
        f'Максимум: {values.max():.2f}',
        f'Значений выше среднего: {len(above_average)}',
        f'Форма таблицы (mpg, weight): {table.shape}',
        'Первые три строки и два столбца:',
        str(table[:3, :2])
    ]
