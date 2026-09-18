"""
#3. [D] Сбалансированные фигурные скобки
На вход подается число n.
Сгенерируйте все возможные сбалансированне комбинации из 2*n фигурных скобок.
(Напр., {{}}, {}{} - сбалансированные комбинации, }}{{ - несбалансированная).
Выведите их в порядке, обратном лексикографическому.

Ограничения:
        1<=n<=9
"""

tests = [
    {"input": 2, "output": "{}{}\n{{}}"},
    {"input": 3, "output": "{}{}{}\n{}{{}}\n{{}}{}\n{{}{}}\n{{{}}}"},
]


def main(n: int) -> str:
    if not (1 <= n or n <= 9):
        raise TypeError("Limit reached")

    global result
    result = ""

    def recursive(brackets: str = "", l_used: int = 0, r_used: int = 0):
        if l_used < n and r_used < n:
            if l_used == r_used:
                recursive(brackets=brackets + "{", l_used=l_used + 1, r_used=r_used)
            elif l_used > r_used:
                recursive(brackets=brackets + "{", l_used=l_used + 1, r_used=r_used)
                recursive(brackets=brackets + "}", l_used=l_used, r_used=r_used + 1)
        else:
            global result
            result = brackets + "}" * (n - r_used) + "\n" + result
        return result.strip()

    return recursive()


for test in tests:
    assert main(test["input"]) == test["output"]

print("Succesful completion!")

# print(main(3))
