import numpy as np

def assess_quality(hist):
    total = hist.sum()
    clip_left = hist[:5].sum() / total
    clip_right = hist[-5:].sum() / total

    spread = np.count_nonzero(hist) / 256
    mean = (hist * np.arange(256)).sum() / total

    score = 1.0
    if clip_left > 0.02 or clip_right > 0.02:
        score -= 0.4
    if spread < 0.5:
        score -= 0.3
    if mean < 50 or mean > 205:
        score -= 0.2

    return max(score, 0.0)
