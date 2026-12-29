"""PageRank: a page matters when pages that matter link to it."""

LINKS = {"home": ["blog", "shop"], "blog": ["home"], "shop": ["home", "blog"], "ads": ["home"]}


def page_rank(links, damping=0.85, rounds=50):
    rank = dict.fromkeys(links, 1 / len(links))
    for _ in range(rounds):
        new = dict.fromkeys(links, (1 - damping) / len(links))
        for page, targets in links.items():
            for target in targets:
                new[target] += damping * rank[page] / len(targets)
        rank = new
    return rank


for page, score in sorted(page_rank(LINKS).items(), key=lambda item: -item[1]):
    print(f"{page:<5}{score:.3f}")
