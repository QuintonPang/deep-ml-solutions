"""Reshape a rectangular matrix in row-major order using pure Python."""


def reshape_matrix(a: list[list[int | float]], new_shape: tuple[int, int]) -> list[list[int | float]]:
    rows, cols = new_shape
    if not a or rows <= 0 or cols <= 0:
        return []
    if len(a) * len(a[0]) != rows * cols:
        return []
    flat = []
    for i in range(len(a)):
        for j in range(len(a[i])):
            flat.append(a[i][j])
    ans = [[0 for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            ans[i][j] = flat[i * cols + j]
    return ans


if __name__ == "__main__":
    assert reshape_matrix([[1, 2], [3, 4], [5, 6]], (2, 3)) == [[1, 2, 3], [4, 5, 6]]
    assert reshape_matrix([[1, 2]], (2, 2)) == []
