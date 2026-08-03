"""
This week's question:
Given an array of strings A, and an array of indexes B, reorder the strings in array A with the given indices in array B.
You can choose to do this in-place, or return a new array. As you decide which route to take, think... which is more efficient?

Example:

let a = ['C', 'D', 'E', 'F', 'G', 'H'];
let b = [3, 0, 4, 1, 2, 5];

> reorder(a, b) // a is now ['D', 'F', 'G', 'C', 'E', 'H']
"""


def reorder(a: list[str], b: list[int]) -> list[str]:
    c = []
    for char, i in zip(a, b):
        c.insert(i, char)
    return c


a = ["C", "D", "E", "F", "G", "H"]
b = [3, 0, 4, 1, 2, 5]

print(reorder(a, b))
