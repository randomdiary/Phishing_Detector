# domain_intel.py

import whois
import datetime
from urllib.parse import urlparse

def get_domain_age(url):
    try:
        domain = urlparse(url).netloc
        info = whois.whois(domain)

        creation_date = info.creation_date
        if isinstance(creation_date, list):
            creation_date = creation_date[0]

        if not creation_date:
            return 9999

        age_days = (datetime.datetime.now() - creation_date).days
        return age_days

    except:
        return 9999