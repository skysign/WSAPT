from collections import deque

def win(b, ox):
    # 가로로 같은 모양 연속 3개
    if b[0][0] == ox and b[0][1] == ox and b[0][2] == ox:
        return True
    if b[1][0] == ox and b[1][1] == ox and b[1][2] == ox:
        return True
    if b[2][0] == ox and b[2][1] == ox and b[2][2] == ox:
        return True

    # 세로로 같은 모양 연속 3개
    if b[0][0] == ox and b[1][0] == ox and b[2][0] == ox:
        return True
    if b[0][1] == ox and b[1][1] == ox and b[2][1] == ox:
        return True
    if b[0][2] == ox and b[1][2] == ox and b[2][2] == ox:
        return True

    # 대각선으로 같은 모양 연속 3개
    if b[0][0] == ox and b[1][1] == ox and b[2][2] == ox:
        return True
    if b[0][2] == ox and b[1][1] == ox and b[2][0] == ox:
        return True

    return False

def solution(board):
    nO, nX = 0, 0

    for r in range(len(board)):
        for c in range(len(board[0])):
            if board[r][c] == 'O':
                nO += 1
            elif board[r][c] == 'X':
                nX += 1

    # 규칙 어긴 경우, 둘다 이긴 경우
    if win(board, 'O') and win(board, 'X'):
        return 0

    # 규칙 어긴 경우, X의 개수가 많음
    if nO < nX:
        return 0

    # 규칙 어긴 경우, O 돌의 개수가 2개 이상 많은 경우
    if nO - nX >= 2:
        return 0

    # O가 이겼으면, O의 개수가 X의 개수보다 1커야 함
    if win(board, 'O'):
        if nO - nX != 1:
            return 0

    # X가 이겼으면 O의 개수와 X의 개수가 같아야함
    if win(board, 'X'):
        if nX != nO:
            return 0

    return 1