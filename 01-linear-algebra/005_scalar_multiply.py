def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    for i in range (len(matrix)):
        for j in range (len(matrix[i])):
            matrix[i][j] = matrix[i][j] * scalar
    return matrix


if __name__ == "__main__":
    assert scalar_multiply([[1, 2], [3, 4]], 2) == [[2, 4], [6, 8]]
    assert scalar_multiply([[1, 2]], 0) == [[0, 0]]
