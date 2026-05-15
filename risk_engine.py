# risk_engine.py

from security_signals import get_security_signals
from domain_intel import get_domain_age

def calculate_risk(url, ml_prob):

    signals = get_security_signals(url)
    age = get_domain_age(url)

    score = ml_prob * 50

    if signals["has_ip"]: score += 20
    if signals["no_https"]: score += 10
    if signals["has_at"]: score += 15
    if signals["long_url"]: score += 10
    if signals["suspicious_tld"]: score += 25

    if age < 30:
        score += 25
    elif age < 180:
        score += 10

    return min(score, 100)