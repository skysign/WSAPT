def solution(sequence, k):
    answer = [0, len(sequence) - 1]
    idxLeft, idxRight = 0, 0
    sum = sequence[0]

    while idxLeft <= idxRight:
        if sum < k:
            idxRight += 1
            if idxRight >= len(sequence):
                break
            sum += sequence[idxRight]
        elif sum > k:
            sum -= sequence[idxLeft]
            idxLeft += 1
        else: # sum == k
            answer_local = [idxLeft, idxRight]
            if answer_local[1] - answer_local[0] < answer[1] - answer[0]:
                answer = answer_local
            idxRight += 1
            if idxRight < len(sequence):
                sum += sequence[idxRight]
            else:
                break

    return answer