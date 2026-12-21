"""Transpose a rectangular matrix using pure Python."""


def transpose_matrix(a: list[list[int | float]]) -> list[list[int | float]]:
    if not a:
        return []
    rows, cols = len(a), len(a[0])
    ans = [[0 for _ in range(rows)] for _ in range(cols)]
    for i in range(rows):
        for j in range(cols):
            ans[j][i] = a[i][j]
    return ans


if __name__ == "__main__":
    assert transpose_matrix([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
