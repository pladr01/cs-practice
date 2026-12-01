import numpy as np

def make_table(rows: int, columns: int) -> list[list[int]]:
    a=np.array(rows*columns)
    a.reshape(rows,columns)
    return a.tolist()

def rectangle(matrix: list[list[float]],
              row_start: int, row_stop: int,
              column_start: int, column_stop: int) -> list[list[float]]:
    a=np.array(matrix[row_start:row_stop,column_start:column_stop])
    a=a[row_start:row_stop,column_start:column_stop]
    return a.tolist()

def replace_rectangle(matrix: list[list[float]],
                      row_start: int, row_stop: int, column_start: int,
                      column_stop: int, value: float) -> list[list[float]]:
    a = np.array(matrix, dtype=float)
    a[row_start:row_stop, column_start:column_stop] = value
    return a.tolist()

def matrix_vector_product(matrix: list[list[float]],vector: list[float]) -> list[float]:
    a = np.array(matrix)
    b = np.array(vector)
    return (a @ b).tolist()

def matrix_multiply(left: list[list[float]],
                    right: list[list[float]]) -> list[list[float]]:
    a = np.array(left)
    b = np.array(right)
    return (a @ b).tolist()

def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    a = np.array(matrix)
    return a.T.tolist()

def solve_system(matrix: list[list[float]],
                 vector: list[float]) -> list[float]:
    a = np.array(matrix)
    b = np.array(vector)
    return np.linalg.solve(a, b).tolist()

def tensor_channel_mean(tensor: list) -> list:
    a = np.array(tensor)
    return a.mean(axis=-1).tolist()

def point_distance(first: list[float],
                   second: list[float]) -> float:
    a = np.array(first, dtype=float)
    b = np.array(second, dtype=float)
    return float(np.linalg.norm(a - b))