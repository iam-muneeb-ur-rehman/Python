"""Disjoint set (union-find): who belongs to the same group?"""


class DisjointSet:
    def __init__(self, items):
        self.parent = {item: item for item in items}

    def find(self, item):
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])  # shorten the path
        return self.parent[item]

    def union(self, a, b):
        self.parent[self.find(a)] = self.find(b)


friends = DisjointSet(["Ali", "Sara", "Omar", "Hina"])
friends.union("Ali", "Sara")
friends.union("Sara", "Omar")
print("Ali and Omar:", friends.find("Ali") == friends.find("Omar"))
print("Ali and Hina:", friends.find("Ali") == friends.find("Hina"))
