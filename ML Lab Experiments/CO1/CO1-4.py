import math
from collections import Counter

def entropy(data):
    labels = [row[-1] for row in data]
    total = len(labels)
    counts = Counter(labels)

    ent = 0
    for count in counts.values():
        p = count / total
        ent -= p * math.log2(p)
    return ent


def information_gain(data, attribute_index):
    total_entropy = entropy(data)
    values = set(row[attribute_index] for row in data)

    weighted_entropy = 0
    for value in values:
        subset = [row for row in data if row[attribute_index] == value]
        weighted_entropy += (len(subset) / len(data)) * entropy(subset)

    return total_entropy - weighted_entropy


def id3(data, attributes):
    labels = [row[-1] for row in data]
    if labels.count(labels[0]) == len(labels):
        return labels[0]

    if not attributes:
        return Counter(labels).most_common(1)[0][0]

    gains = [(information_gain(data, attr), attr) for attr in attributes]
    best_attr = max(gains)[1]
    tree = {best_attr: {}}

    attr_values = set(row[best_attr] for row in data)
    for value in attr_values:
        subset = [row for row in data if row[best_attr] == value]
        remaining_attrs = [a for a in attributes if a != best_attr]
        tree[best_attr][value] = id3(subset, remaining_attrs)

    return tree


dataset = [
    ['Sunny', 'Hot', 'High', 'Weak', 'No'],
    ['Sunny', 'Hot', 'High', 'Strong', 'No'],
    ['Overcast', 'Hot', 'High', 'Weak', 'Yes'],
    ['Rain', 'Mild', 'High', 'Weak', 'Yes'],
    ['Rain', 'Cool', 'Normal', 'Weak', 'Yes']
]

attributes = list(range(len(dataset[0]) - 1))
decision_tree = id3(dataset, attributes)

print("Decision Tree:")
print(decision_tree)
