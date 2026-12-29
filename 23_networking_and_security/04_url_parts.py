"""Take a web address apart and build one."""

from urllib.parse import parse_qs, urlencode, urlsplit

parts = urlsplit("https://shop.example.com:8443/search?q=red+shoes&page=2#top")
print(parts.scheme, parts.hostname, parts.port, parts.path, parts.fragment)
print(parse_qs(parts.query))
print("https://example.com/?" + urlencode({"city": "Lahore & Multan", "n": 5}))
