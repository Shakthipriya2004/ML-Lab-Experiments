def bayes_classification(p_yes, p_no, p_x_given_yes, p_x_given_no):
   
    p_yes_given_x = (p_x_given_yes * p_yes) / (
        p_x_given_yes * p_yes + p_x_given_no * p_no
    )
    p_no_given_x = 1 - p_yes_given_x
    predicted_class = "Yes" if p_yes_given_x > p_no_given_x else "No"

    return {
        "P(Yes|X)": p_yes_given_x,
        "P(No|X)": p_no_given_x,
        "Predicted Class": predicted_class
    }
p_yes = 0.6
p_no = 0.4
p_x_given_yes = 0.7
p_x_given_no = 0.2

result = bayes_classification(p_yes, p_no, p_x_given_yes, p_x_given_no)

print("Posterior Probability (Yes):", result["P(Yes|X)"])
print("Posterior Probability (No):", result["P(No|X)"])
print("Predicted Class:", result["Predicted Class"])
