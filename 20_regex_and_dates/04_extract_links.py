"""Extract web addresses from text."""

import re

text = "See https://example.com/docs?page=2 and http://example.org. Not a link: example"
print([link.rstrip(".,") for link in re.findall(r"https?://\S+", text)])
