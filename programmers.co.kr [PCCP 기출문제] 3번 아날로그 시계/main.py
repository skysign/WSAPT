def solution(h1, m1, s1, h2, m2, s2):
    answer = 0
    seconds_begin = h1 * 3600 + m1 * 60 + s1
    seconds_end = h2 * 3600 + m2 * 60 + s2

    # current_s + 1 초로 비교함으로, 0시나 12시는 미리 1초 +1 하고 시작
    if seconds_begin == 0 * 3600 or seconds_begin == 12 * 3600:
        answer += 1

    for current_s in range(seconds_begin, seconds_end):
        # 시침은 1초에 30/3600도 이동
        # a_h1 = current_s / 30 / 3600 % 360
        # 분침은 1총에 6/60도 이동
        # a_m1 = current_s * 6 / 60 % 360
        # 초침은 1초에 6도 이동
        a_h1 = current_s / 120 % 360
        a_m1 = current_s / 10 % 360
        a_s1 = current_s * 6 % 360

        a_h2 = (current_s + 1) / 120 % 360
        a_m2 = (current_s + 1) / 10 % 360
        a_s2 = (current_s + 1) * 6 % 360

        if a_h2 == 0:
            a_h2 = 360

        if a_m2 == 0:
            a_m2 = 360

        if a_s2 == 0:
            a_s2 = 360

        debug_h = current_s // 3600
        debug_m = (current_s % 3600) // 60
        debug_s = current_s % 60

        # 초침이 시침을 만나고 지나감
        if a_s1 < a_h1 and a_h2 <= a_s2:
            answer += 1

        # 초침이 분침을 만나고 지나감
        if a_s1 < a_m1 and a_m2 <= a_s2:
            answer += 1

        # 초침과 시침이 같은 0도에 있음
        # if a_h1 == a_m1 or a_h2 == a_m2:
        # if a_h1 == a_m1 == a_s1 or a_h2 == a_m2 == a_s2:
        # if a_h1 == a_m1 == a_s1 or a_h2 == a_m2 == a_s2:
        if a_s2 == a_h2 and a_h2 == a_m2:
            answer -= 1

    return answer
