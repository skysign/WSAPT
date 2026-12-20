def convert_to_minutes(hour_minute):
    hour, minute = hour_minute.split(':')
    return (int(hour) * 60) + int(minute)

def solution(plans):
    answer = []
    myplans = [[convert_to_minutes(begin), int(duration), name] for name, begin, duration in plans ]
    myplans.sort()

    stack = []
    time_crnt = 0

    for plan in myplans:
        gap = plan[0] - time_crnt

        while stack and gap > 0:
            if gap >= stack[-1][1]:
                gap -= stack[-1][1]
                answer.append(stack.pop()[2])
            else:
                stack[-1][1] -= gap
                break

        stack.append(plan)
        time_crnt = plan[0]

    while stack:
        answer.append(stack.pop()[2])

    return answer
