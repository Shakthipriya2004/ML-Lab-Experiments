def classify(hypothesis, instance):
    for h, x in zip(hypothesis, instance):
        if h != '?' and h != x:
            return "No"
    return "Yes"

hypothesis = ['Sunny', 'Warm', '?', 'Strong', '?', '?']

test_examples = [
    ['Sunny', 'Warm', 'High', 'Strong', 'Cool', 'Same'],
    ['Rainy', 'Cold', 'High', 'Strong', 'Warm', 'Change']
]

for example in test_examples:
    result = classify(hypothesis, example)
    print("Example:", example, "=> Prediction:", result)
