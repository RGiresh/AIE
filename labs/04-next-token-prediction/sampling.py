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


for T in [0.25, 0.5, 1.0, 2.0, 4.0]:
    # scaled = apply_temperature(logits, T)
    # print("Scaled logits for T =", T, ":", scaled)
    # probs = softmax(scaled)
    # print("T =", T, "---->", probs)

    probs = softmax(apply_temperature(logits, T))
    print("T =", T, "top =", max(probs))

def top_k_sampling(probs, k):
    '''Keep the top k probabilities and set the rest to zero, then renormalize(divide by the sum of the remaining probabilities)'''
    # Create a copy of the probabilities list
    sampled_probs = probs.copy()
    # Get the indices of the top-k probabilities
    top_k_indices = sorted(range(len(sampled_probs)), key=lambda i: sampled_probs[i], reverse=True)[:k]
    # Set the rest to zero
    for i in range(len(sampled_probs)):
        if i not in top_k_indices:
            sampled_probs[i] = 0
    # Renormalize
    total = sum(sampled_probs)
    if total > 0:
        sampled_probs = [p / total for p in sampled_probs]
    return sampled_probs

def top_p_sampling(probs, p):
    ''' pair each prob with its index, sort high -> low'''
    ranked = sorted(enumerate(probs), key=lambda x: x[1], reverse=True)

    kept = set()
    running = 0.0
    for idx, prob in ranked:
        kept.add(idx)
        running += prob
        if running >= p:
            break

    # zero out the rest, then renormalize
    filtered = [prob if i in kept else 0.0 for i, prob in enumerate(probs)]
    total = sum(filtered)
    return [x / total for x in filtered]


probs = [0.50, 0.25, 0.15, 0.07, 0.03]
print(top_k_sampling(probs, k=3))
print(top_p_sampling(probs, p=0.9))