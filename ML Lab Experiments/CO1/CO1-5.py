def heuristic(hypothesis, examples):
    score = 0
    for example in examples:
        match = True
        for h, x in zip(hypothesis, example[:-1]):
            if h != '?' and h != x:
                match = False
                break
        if match and example[-1] == 'Yes':
            score += 1
    return score


hypotheses = [
    ['Sunny', '?', '?', '?'],
    ['Sunny', 'Warm', '?', '?'],
    ['?', 'Warm', '?', '?'],
    ['?', '?', '?', '?']
]

examples = [
    ['Sunny', 'Warm', 'Normal', 'Yes'],
    ['Sunny', 'Cold', 'High', 'No'],
    ['Rainy', 'Warm', 'High', 'No']
]

best_hypothesis = None
best_score = -1

for h in hypotheses:
    score = heuristic(h, examples)
    print("Hypothesis:", h, "Score:", score)
    if score > best_score:
        best_score = score
        best_hypothesis = h

print("\nBest Hypothesis based on heuristic:", best_hypothesis)
