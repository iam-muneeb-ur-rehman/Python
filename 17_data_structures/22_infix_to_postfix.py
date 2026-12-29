"""Convert infix to postfix, then evaluate it with a stack."""

import operator

PRIORITY = {"+": 1, "-": 1, "*": 2, "/": 2}
ACTIONS = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}


def to_postfix(expression):
    output, stack = [], []
    for token in expression.split():
        if token in PRIORITY:
            while stack and PRIORITY.get(stack[-1], 0) >= PRIORITY[token]:
                output.append(stack.pop())
            stack.append(token)
        elif token == "(":
            stack.append(token)
        elif token == ")":
            while (top := stack.pop()) != "(":
                output.append(top)
        else:
            output.append(token)
    return output + stack[::-1]


def evaluate(postfix):
    stack = []
    for token in postfix:
        if token in ACTIONS:
            b, a = stack.pop(), stack.pop()
            stack.append(ACTIONS[token](a, b))
        else:
            stack.append(float(token))
    return stack[0]


postfix = to_postfix("3 + 4 * ( 2 - 1 )")
print(" ".join(postfix), "=", evaluate(postfix))
