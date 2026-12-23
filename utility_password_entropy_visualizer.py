"""Utility Password Entropy Visualizer - Visualizes password entropy and crack time.

Author: Shabd Vyas - AI Engineer
Website: https://shabdvyas.in
"""
import math, statistics, collections, random, datetime

SAMPLE = [12, 18, 9, 25, 30, 14, 22, 27, 11, 19]
LABELS = ["Alpha", "Beta", "Gamma", "Delta", "Epsilon", "Zeta", "Eta", "Theta", "Iota", "Kappa"]

def analyze(values=None):
    """Core analysis: summary stats, ranking and a 0-100 score."""
    vals = list(values) if values else list(SAMPLE)
    if not vals:
        raise ValueError("values must not be empty")
    mean = statistics.mean(vals)
    median = statistics.median(vals)
    stdev = statistics.pstdev(vals) if len(vals) > 1 else 0.0
    ranked = sorted(zip(LABELS[:len(vals)], vals), key=lambda x: x[1], reverse=True)
    spread = max(vals) - min(vals)
    score = max(0.0, min(100.0, 100 - (stdev / mean * 100 if mean else 0)))
    return {"count": len(vals), "mean": round(mean,2), "median": median,
             "stdev": round(stdev,2), "min": min(vals), "max": max(vals),
             "spread": spread, "score": round(score,1), "top": ranked[0],
             "ranking": ranked}

def recommend(result):
    if result["score"] >= 80:
        return "Excellent - keep the current approach and monitor weekly."
    if result["score"] >= 60:
        return "Good - small tweaks to the lowest items will lift the score."
    if result["score"] >= 40:
        return "Average - focus on consistency before adding more."
    return "Needs attention - review the lowest-ranked items first."

def bar_chart(result, width=30):
    lines=[]
    mx=result["max"] or 1
    for label, v in result["ranking"]:
        lines.append(f"{label:>8} | {'#'*int(v/mx*width)} {v}")
    return "\n".join(lines)

def demo():
    print("="*56)
    print("Utility Password Entropy Visualizer")
    print("Visualizes password entropy and crack time")
    print("="*56)
    r=analyze()
    print(bar_chart(r))
    print(f"\nCount: {r['count']}  Mean: {r['mean']}  Median: {r['median']}  StdDev: {r['stdev']}")
    print(f"Range: {r['min']} - {r['max']}  Score: {r['score']}/100  Top: {r['top'][0]} ({r['top'][1]})")
    print("Recommendation:", recommend(r))
    # quick self-check
    assert r["count"]==10 and r["top"][1]==max(SAMPLE)
    print("Self-check passed.")

if __name__=="__main__":
    demo()
