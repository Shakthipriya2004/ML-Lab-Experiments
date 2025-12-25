
def candidate_elimination(data):
    num_attributes = len(data[0]) - 1

    S = ['0'] * num_attributes
    G = [['?'] * num_attributes]

    for instance in data:
        if instance[-1] == 'Yes': 
            for i in range(num_attributes):
                if S[i] == '0':
                    S[i] = instance[i]
                elif S[i] != instance[i]:
                    S[i] = '?'

            G = [g for g in G if all(g[i] == '?' or g[i] == S[i] for i in range(num_attributes))]

        else: 
            new_G = []
            for g in G:
                for i in range(num_attributes):
                    if g[i] == '?' and S[i] != instance[i]:
                        new_hypothesis = g.copy()
                        new_hypothesis[i] = S[i]
                        new_G.append(new_hypothesis)
            G = new_G

        print("S:", S)
        print("G:", G)
        print("-------------------")

    return S, G


training_data = [
    ['Sunny', 'Warm', 'Normal', 'Strong', 'Warm', 'Same', 'Yes'],
    ['Sunny', 'Warm', 'High', 'Strong', 'Warm', 'Same', 'Yes'],
    ['Rainy', 'Cold', 'High', 'Strong', 'Warm', 'Change', 'No'],
    ['Sunny', 'Warm', 'High', 'Strong', 'Cool', 'Change', 'Yes']
]

S, G = candidate_elimination(training_data)

print("Final Specific Boundary:", S)
print("Final General Boundary:", G)
