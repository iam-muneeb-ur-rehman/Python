"""Can rivals be split into two teams with no rivals together?"""


def two_teams(rivals):
    team = {}
    for start in rivals:
        if start in team:
            continue
        team[start] = 0
        stack = [start]
        while stack:
            node = stack.pop()
            for rival in rivals[node]:
                if rival not in team:
                    team[rival] = 1 - team[node]
                    stack.append(rival)
                elif team[rival] == team[node]:
                    return None
    return team


print(two_teams({"A": "BD", "B": "AC", "C": "BD", "D": "AC"}))
print(two_teams({"A": "BC", "B": "AC", "C": "AB"}))
