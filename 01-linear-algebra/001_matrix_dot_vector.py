"""Matrix-vector dot product using pure Python."""


def matrix_dot_vector(a: list[list[int | float]], b: list[int | float]) -> list[int | float] | int:
    result = []
    for row in a:
        if len(row) != len(b):
            return -1
        total = 0
        for i in range(len(b)):
            total += row[i] * b[i]
        result.append(total)
    return result


if __name__ == "__main__":
    assert matrix_dot_vector([[1, 2], [3, 4], [5, 6]], [2, 3]) == [8, 18, 28]
    assert matrix_dot_vector([[1, 2]], [1]) == -1
