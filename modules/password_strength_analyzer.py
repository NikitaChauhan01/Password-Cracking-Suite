import math

def analyze(password):
    length = len(password)
    charset = 26
    entropy = length * math.log2(charset)

    if entropy < 40:
        return "Weak", entropy
    elif entropy < 60:
        return "Moderate", entropy
    else:
        return "Strong", entropy
