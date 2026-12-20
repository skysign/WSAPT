import sys


def solution(board):
    n_rows = len(board) + 2
    n_cols = len(board[0]) + 2
    myboard = [['D'] * n_cols for _ in range(n_rows)]
    visited = [[sys.maxsize] * n_cols for _ in range(n_rows)]
    red_r, red_c = 0, 0

    for r in range(len(board)):
        for c in range(len(board[0])):
            myboard[r + 1][c + 1] = board[r][c]
            if board[r][c] == 'R':
                myboard[r + 1][c + 1] = '.'
                red_r, red_c = r + 1, c + 1

    drc = [[-1, 0], [0, 1], [1, 0], [0, -1]]
    answer = sys.maxsize

    def move_robot(myboard, r, c, dr, dc):
        while myboard[r + dr][c + dc] != 'D':
            r, c = r + dr, c + dc
        return r, c

    def dfs(myboard, bgn_r, bgn_c, visited, depth):
        nonlocal answer

        if visited[bgn_r][bgn_c] <= depth:
            return

        visited[bgn_r][bgn_c] = depth

        for dr, dc in drc:
            new_r, new_c = move_robot(myboard, bgn_r, bgn_c, dr, dc)
            if visited[new_r][new_c] <= depth:
                continue

            if myboard[new_r][new_c] == 'G':
                answer = min(answer, depth + 1)
            else:
                dfs(myboard, new_r, new_c, visited, depth + 1)

    dfs(myboard, red_r, red_c, visited, 0)

    if answer == sys.maxsize:
        return -1

    return answer
