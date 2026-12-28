import math
"""
Resolves the word "it" in: "The trophy didn't fit in the suitcase because it was too big."
"""
def dot(a, b):
    '''Compute the dot product of two vectors a and b'''
    return sum([x * y for x, y in zip(a, b)])

def softmax(scores):
    '''Compute the softmax of a list of scores'''
    exp_scores = [math.exp(s) for s in scores]
    sum_exp_scores = sum(exp_scores)
    return [s / sum_exp_scores for s in exp_scores]

def attention(query, keys, values):
    '''Compute the attention output given a query, keys, and values'''
    scores = [dot(query, k) for k in keys]
    weights =  softmax(scores)
    output = [sum(w * v for w, v in zip(weights, value)) for value in zip(*values)]
    return output

for scores in ([2, 0], [2, 2], [5, 0]):
    w = softmax(scores)
    print(scores, "--->", w, "--->", "sum ===", sum(w))

query = [1, 0]
keys = [[2, 0], [0, 1]] # trophy, suitcase
values = [[1, 0], [0, 1]]

print("Scores :", [dot(query, k) for k in keys])
print("Weights :", softmax([dot(query, k) for k in keys]))
print("Output :", attention(query, keys, values))