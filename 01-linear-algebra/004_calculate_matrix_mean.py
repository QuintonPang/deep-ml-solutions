def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    means = []
    rows = len(matrix)
    columns = len(matrix[0])
    if mode == 'column':
        for i in range (columns):
            total = 0
            for j in range (rows):
                total += matrix[j][i]
            means.append(total / rows)
    elif mode == 'row':
        for i in range (rows):
            total = 0
            for j in range (columns):
                total += matrix[i][j]
            means.append(total / columns)

    else:
        return -1
    return means


if __name__ == "__main__":
    assert calculate_matrix_mean([[1, 2], [3, 4]], "row") == [1.5, 3.5]
    assert calculate_matrix_mean([[1, 2], [3, 4]], "column") == [2.0, 3.0]
