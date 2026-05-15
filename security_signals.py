# security_signals.py

import re

def get_security_signals(url):

    return {
        "has_ip": bool(re.search(r"\d+\.\d+\.\d+\.\d+", url)),
        "no_https": not url.startswith("https"),
        "has_at": "@" in url,
        "long_url": len(url) > 75,
        "suspicious_tld": any(t in url for t in [".tk", ".ml", ".ga", ".cf", ".click"])
    }