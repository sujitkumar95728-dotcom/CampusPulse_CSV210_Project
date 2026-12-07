#!/usr/bin/env python3
"""Simple explainable deployment-risk score from CI and monitoring signals.

Usage: python scripts/deployment_risk.py --test-failures 0 --error-rate 0.01 --cpu 45
This is a transparent rule-based demonstration, not a trained AI model.
"""
import argparse

def assess(test_failures, error_rate, cpu):
    score = 0
    reasons = []
    if test_failures > 0:
        score += 60
        reasons.append("one or more tests failed (+60)")
    if error_rate >= 0.05:
        score += 30
        reasons.append("HTTP error rate is at least 5% (+30)")
    elif error_rate >= 0.02:
        score += 15
        reasons.append("HTTP error rate is at least 2% (+15)")
    if cpu >= 90:
        score += 20
        reasons.append("CPU usage is at least 90% (+20)")
    elif cpu >= 75:
        score += 10
        reasons.append("CPU usage is at least 75% (+10)")
    score = min(score, 100)
    action = "BLOCK DEPLOYMENT" if score >= 60 else "DEPLOY WITH CAUTION" if score >= 25 else "LOW RISK: DEPLOY"
    return score, action, reasons

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--test-failures", type=int, default=0)
    p.add_argument("--error-rate", type=float, default=0.0)
    p.add_argument("--cpu", type=float, default=0.0)
    a = p.parse_args()
    score, action, reasons = assess(a.test_failures, a.error_rate, a.cpu)
    print(f"Deployment risk score: {score}/100")
    print(f"Recommendation: {action}")
    print("Signals:", "; ".join(reasons) if reasons else "No risk signals detected")
