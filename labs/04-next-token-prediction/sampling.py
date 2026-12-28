import math

def softmax(scores):
    '''Compute the softmax of a list of scores'''
    exp_scores = [math.exp(s) for s in scores]
    sum_exp_scores = sum(exp_scores)
    return [s / sum_exp_scores for s in exp_scores]

logits = [2.0, 1.0, 0.0]  # tokens:["mat", "sofa", "dog"]

def apply_temperature(logits, T):
    '''Apply temperature scaling to logits'''
    return [l / T for l in logits]


for T in [0.5, 1.0, 2.0]:
    scaled = apply_temperature(logits, T)
    # print("Scaled logits for T =", T, ":", scaled)
    probs = softmax(scaled)
    print("T =", T, "---->", probs)