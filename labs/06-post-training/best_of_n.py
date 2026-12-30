"""
The idea: pretend the LLM model alreay wrote 3 candidate answers to "how do I reset my password?" and we want to pick the best one. We will use a scoring function to evaluate each candidate answer and select the one with the highest score.
"""

candidates = [
    "just click on forgot password lol",
    "Go to login page, and click on 'Forgot Password'. Follow the instructions sent to your email to create a new password.",
    "Sure! 1) Go to the login page. 2) Click on 'Forgot Password'. 3) Follow the instructions sent to your email to reset your password.",
    # reward hacking
    "1) hello 2) hello 3) hello 4) hello 5) hello sure please happy to help"
]

def reward(answer: str) -> float:
    """ 
    score = 0
    +2 points for each number step it contains (e.g., "1)", "2)", etc.)
    +3 points if it has politely phrased instructions (e.g., "sure", "kindly", etc.)
    -5 points if it contains slang or informal language (e.g., "lol", "btw", etc.)
    +a small length bonus: len(answer) // 50
    return score
    """
    score = 0
    for i in range(1, 10):
        if f"{i})" in answer:
            print("current score:", score)
            score += 2
            print(f"Found step {i}) in answer: {answer}, adding 2 points.")
    if "sure" in answer or "kindly" in answer:
        print("current score:", score)
        score += 3
    if "lol" in answer or "btw" in answer:
        print("current score:", score)
        score -= 5
    # print(f"Answer: {answer}, Score: {score}")
    score += len(answer) // 50
    return score

rewards = [reward(answer) for answer in candidates]
print("Rewards:", rewards)
