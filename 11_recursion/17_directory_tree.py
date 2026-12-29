"""Print a nested structure as a tree."""

project = {
    "src": {"main.py": None, "utils": {"io.py": None, "math.py": None}},
    "README.md": None,
}


def show(tree, prefix=""):
    names = list(tree)
    for name in names:
        last = name == names[-1]
        print(prefix + ("└── " if last else "├── ") + name)
        if tree[name]:
            show(tree[name], prefix + ("    " if last else "│   "))


show(project)
