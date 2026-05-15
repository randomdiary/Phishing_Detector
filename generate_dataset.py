import pandas as pd
import random
import string
import os
random.seed(42)

# ── Auto-create dataset folder (fixes OSError on Windows) ────────────────────
os.makedirs("dataset", exist_ok=True)
print("[INFO] 'dataset' folder ready.")

safe_domains = [
    "google.com", "youtube.com", "facebook.com", "amazon.com", "wikipedia.org",
    "twitter.com", "linkedin.com", "github.com", "stackoverflow.com", "reddit.com",
    "microsoft.com", "apple.com", "netflix.com", "spotify.com", "dropbox.com",
    "adobe.com", "salesforce.com", "zoom.us", "slack.com", "notion.so",
    "medium.com", "quora.com", "pinterest.com", "instagram.com", "whatsapp.com",
    "bbc.com", "cnn.com", "nytimes.com", "theguardian.com", "reuters.com",
    "coursera.org", "udemy.com", "khanacademy.org", "edx.org", "mit.edu",
    "harvard.edu", "stanford.edu", "berkeley.edu", "yale.edu", "columbia.edu",
]

safe_paths = [
    "/", "/home", "/about", "/contact", "/products", "/services",
    "/blog", "/news", "/help", "/support", "/faq", "/pricing",
    "/login", "/signup", "/dashboard", "/profile", "/settings",
    "/search?q=python", "/docs/api", "/category/tech", "/article/12345",
    "/user/john", "/page/2", "/gallery", "/portfolio", "/careers",
]

phishing_templates = [
    "http://secure-{bank}-login.{tld}/verify/account",
    "http://www.{bank}-secure.{tld}/login/update",
    "http://{rand}.com/paypal/login/confirm",
    "http://account-verify-{rand}.tk/secure",
    "http://update-your-{bank}-info.ml/login",
    "http://{rand}-secure-login.ga/verify",
    "http://www.{bank}login-secure.{tld}/update/info",
    "http://signin-{bank}-verify.cf/account/secure",
    "http://{rand}{rand2}.ru/paypal/signin",
    "http://verify-account-{bank}.tk/login",
    "http://secure-update-{rand}.ml/bank/login",
    "http://{rand}.xyz/login/verify/secure",
    "http://account-{rand}-verify.ga/update",
    "http://www.secure-signin-{bank}.tk/confirm",
    "http://{rand}{rand2}.click/login/paypal",
    "http://update-secure-{bank}-account.ml/verify",
    "http://{rand}-login-verify.cf/secure/account",
    "http://paypal-secure-{rand}.xyz/signin",
    "http://{rand}.top/verify/login/secure",
    "http://secure-{rand}-bank-login.tk/update",
]

banks = ["paypal", "chase", "citibank", "wellsfargo", "bankofamerica",
         "barclays", "hsbc", "natwest", "lloyds", "santander"]
tlds  = ["com", "net", "org", "info", "biz"]
rands = [''.join(random.choices(string.ascii_lowercase + string.digits, k=random.randint(6,12)))
         for _ in range(200)]

records = []

# Safe URLs — 2000
for _ in range(2000):
    domain = random.choice(safe_domains)
    path   = random.choice(safe_paths)
    scheme = "https" if random.random() > 0.1 else "http"
    records.append({"URL": f"{scheme}://www.{domain}{path}", "Label": 0})

# Extra safe with subdomains
for _ in range(500):
    domain = random.choice(safe_domains)
    sub    = random.choice(["mail", "docs", "drive", "api", "cdn", "blog", "support"])
    records.append({"URL": f"https://{sub}.{domain}/", "Label": 0})

# Phishing URLs — 2000
for _ in range(2000):
    tmpl  = random.choice(phishing_templates)
    bank  = random.choice(banks)
    tld   = random.choice(tlds)
    rand  = random.choice(rands)
    rand2 = random.choice(rands)
    url   = tmpl.format(bank=bank, tld=tld, rand=rand, rand2=rand2)
    records.append({"URL": url, "Label": 1})

# Extra phishing with IPs
for _ in range(300):
    ip  = f"{random.randint(1,255)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,255)}"
    kw  = random.choice(["login", "verify", "secure", "update", "account", "confirm"])
    records.append({"URL": f"http://{ip}/{kw}/paypal", "Label": 1})

# Extra phishing with @ symbol
for _ in range(200):
    rand = random.choice(rands)
    bank = random.choice(banks)
    records.append({"URL": f"http://secure@{rand}.tk/login/{bank}", "Label": 1})

random.shuffle(records)
df = pd.DataFrame(records)
df.to_csv("dataset/phishing_urls.csv", index=False)
print(f"Dataset created: {len(df)} rows")
print(df["Label"].value_counts())
