"""Turn simple Markdown into HTML."""

import re
from html import escape


def inline(text):
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", escape(text))
    text = re.sub(r"\*(.+?)\*", r"<i>\1</i>", text)
    return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', text)


def to_html(markdown):
    lines, in_list = [], False
    for line in markdown.strip().splitlines():
        is_item = line.startswith("- ")
        if is_item != in_list:
            lines.append("<ul>" if is_item else "</ul>")
            in_list = is_item
        if is_item:
            lines.append(f"<li>{inline(line[2:])}</li>")
        elif heading := re.match(r"(#{1,6}) (.+)", line):
            level = len(heading[1])
            lines.append(f"<h{level}>{inline(heading[2])}</h{level}>")
        elif line:
            lines.append(f"<p>{inline(line)}</p>")
    if in_list:
        lines.append("</ul>")
    return "\n".join(lines)


print(to_html("""
# Trip notes
We saw **two** lakes & an *old* fort.
- [map](https://example.com)
- distance < 5 km
"""))
