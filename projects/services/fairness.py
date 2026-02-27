def adjust_fairness(score):
    # Simple bias correction logic
    if score < 40:
        return score + 10
    return score