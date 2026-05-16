import re
from urllib.parse import urlparse

# 1. Check if URL contains IP address
def having_ip(url):
    match = re.search(r'(\d{1,3}\.){3}\d{1,3}', url)
    return 1 if match else 0

# 2. URL length
def url_length(url):
    return len(url)

# 3. HTTPS usage
def https_token(url):
    return 1 if url.startswith("https") else 0

# 4. Count dots
def count_dots(url):
    return url.count('.')

# 5. Count special characters
def count_special_chars(url):
    return len(re.findall(r'[@\-_/%]', url))

# 6. Check @ symbol (very suspicious)
def has_at_symbol(url):
    return 1 if "@" in url else 0

# 7. Check double slash after domain
def has_double_slash(url):
    pos = url.find('//')
    if pos > 6:
        return 1
    return 0

# 8. Check prefix-suffix (- in domain)
def prefix_suffix(url):
    domain = urlparse(url).netloc
    return 1 if '-' in domain else 0

# 9. Count subdomains
def count_subdomains(url):
    domain = urlparse(url).netloc
    return domain.count('.')

# 10. Check if domain length is too long
def domain_length(url):
    domain = urlparse(url).netloc
    return len(domain)

# 🔥 MAIN FUNCTION (IMPORTANT)
def get_features(url):
    return [
        having_ip(url),
        url_length(url),
        https_token(url),
        count_dots(url),
        count_special_chars(url),
        has_at_symbol(url),
        has_double_slash(url),
        prefix_suffix(url),
        count_subdomains(url),
        domain_length(url)
    ]