# Two sets
A = {2, 4, 6}
B = {3, 4, 5, 6}

total = 6  # Total number of outcomes

# Probability of A or B
prob = (len(A) + len(B) - len(A & B)) / total
print("Probability of A or B:", prob)
