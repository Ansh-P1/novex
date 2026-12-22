import json, itertools
from pathlib import Path
HERE = Path(__file__).parent

def ints(s): return list(map(int, s.split()))
def fmt(l): return " ".join(map(str, l))

P = []
def add(num, title, slug, diff, statement, inFmt, outFmt, inputs, ref):
    tests = [{"input": i, "expected": ref(i)} for i in inputs]
    P.append(dict(id=str(num), num=num, title=title, slug=slug, diff=diff,
                  statement=statement, inFmt=inFmt, outFmt=outFmt, tests=tests))

def two_sum(s):
    h, a = s.split("\n"); n, t = ints(h); a = ints(a)
    for i in range(n):
        for j in range(i+1, n):
            if a[i]+a[j] == t: return f"{i} {j}"
add(1, "Two Sum", "two-sum", "Easy",
    ["Given a list of integers nums and an integer target, find the two numbers that add up to target and print their indices.",
     "Exactly one answer exists. You may not use the same element twice. Print the smaller index first."],
    "Line 1: n and target.\nLine 2: n integers.", "Two indices (0-based), separated by a space.",
    ["4 9\n2 7 11 15", "3 6\n3 2 4", "2 6\n3 3", "5 -8\n-3 5 -5 1 2", "6 10\n1 4 8 3 7 9"], two_sum)

def dup(s):
    a = ints(s.split("\n")[1]); return str(len(set(a)) != len(a))
add(217, "Contains Duplicate", "contains-duplicate", "Easy",
    ["Given a list of integers nums, print True if any value appears at least twice, and False if every element is distinct."],
    "Line 1: n.\nLine 2: n integers.", "True or False.",
    ["4\n1 2 3 1", "4\n1 2 3 4", "10\n1 1 1 3 3 4 3 2 4 2", "1\n7", "5\n-1 -2 -3 -4 -1"], dup)

def runsum(s):
    a = ints(s.split("\n")[1]); r = list(itertools.accumulate(a)); return fmt(r)
add(1480, "Running Sum of 1d Array", "running-sum-of-1d-array", "Easy",
    ["Given a list nums, print its running sum: the i-th value is the sum of nums[0] up to nums[i]."],
    "Line 1: n.\nLine 2: n integers.", "n integers separated by spaces.",
    ["4\n1 2 3 4", "5\n1 1 1 1 1", "5\n3 1 2 10 1", "1\n-5", "4\n0 0 0 0"], runsum)

def mco(s):
    a = ints(s.split("\n")[1]); best = cur = 0
    for x in a:
        cur = cur+1 if x == 1 else 0; best = max(best, cur)
    return str(best)
add(485, "Max Consecutive Ones", "max-consecutive-ones", "Easy",
    ["Given a list of 0s and 1s, print the maximum number of consecutive 1s."],
    "Line 1: n.\nLine 2: n values (0 or 1).", "One integer.",
    ["6\n1 1 0 1 1 1", "5\n1 0 1 1 0", "3\n0 0 0", "4\n1 1 1 1", "1\n1"], mco)

def single(s):
    a = ints(s.split("\n")[1]); r = 0
    for x in a: r ^= x
    return str(r)
add(136, "Single Number", "single-number", "Easy",
    ["Every element in nums appears twice except one, which appears once. Print the one that appears once."],
    "Line 1: n.\nLine 2: n integers.", "One integer.",
    ["3\n2 2 1", "5\n4 1 2 1 2", "1\n1", "7\n-1 5 5 -1 9 3 3", "5\n0 8 8 0 6"], single)

def major(s):
    a = ints(s.split("\n")[1]); d = {}
    for x in a: d[x] = d.get(x, 0)+1
    return str(max(d, key=d.get))
add(169, "Majority Element", "majority-element", "Easy",
    ["Print the element that appears more than n/2 times. It is guaranteed to exist."],
    "Line 1: n.\nLine 2: n integers.", "One integer.",
    ["3\n3 2 3", "7\n2 2 1 1 1 2 2", "1\n5", "5\n-1 -1 -1 2 3", "9\n6 5 5 5 6 6 6 6 5"], major)

def missing(s):
    n = int(s.split("\n")[0]); a = ints(s.split("\n")[1]); return str(n*(n+1)//2 - sum(a))
add(268, "Missing Number", "missing-number", "Easy",
    ["nums holds n distinct numbers taken from the range 0 to n. Print the one number in that range that is missing."],
    "Line 1: n.\nLine 2: n integers.", "One integer.",
    ["3\n3 0 1", "2\n0 1", "9\n9 6 4 2 3 5 7 0 1", "1\n0", "4\n4 2 1 0"], missing)

def stock(s):
    a = ints(s.split("\n")[1]); lo = a[0]; best = 0
    for x in a:
        lo = min(lo, x); best = max(best, x-lo)
    return str(best)
add(121, "Best Time to Buy and Sell Stock", "best-time-to-buy-and-sell-stock", "Easy",
    ["prices[i] is the price of a stock on day i. Buy on one day and sell on a later day. Print the maximum profit, or 0 if no profit is possible."],
    "Line 1: n.\nLine 2: n prices.", "One integer.",
    ["6\n7 1 5 3 6 4", "5\n7 6 4 3 1", "1\n5", "5\n2 4 1 7 3", "4\n3 3 3 3"], stock)

def mz(s):
    a = ints(s.split("\n")[1]); r = [x for x in a if x != 0]; r += [0]*(len(a)-len(r)); return fmt(r)
add(283, "Move Zeroes", "move-zeroes", "Easy",
    ["Move all 0s to the end of the list while keeping the order of the non-zero elements. Print the resulting list.",
     "Try to do it in place with two pointers, then print the list."],
    "Line 1: n.\nLine 2: n integers.", "n integers separated by spaces.",
    ["5\n0 1 0 3 12", "1\n0", "4\n1 2 3 4", "5\n0 0 0 0 1", "6\n4 0 5 0 0 6"], mz)

def rem(s):
    h, a = s.split("\n"); n, v = ints(h); a = ints(a); r = [x for x in a if x != v]
    return f"{len(r)}\n{fmt(r)}"
add(27, "Remove Element", "remove-element", "Easy",
    ["Remove every occurrence of val from nums. Keep the other elements in their original order.",
     "Print k, the number of elements left, then on the next line print those k elements."],
    "Line 1: n and val.\nLine 2: n integers.", "Line 1: k.\nLine 2: the first k elements.",
    ["4 3\n3 2 2 3", "8 2\n0 1 2 2 3 0 4 2", "3 5\n1 2 3", "4 1\n1 1 2 1", "5 9\n9 8 9 7 9"], rem)

def rdup(s):
    a = ints(s.split("\n")[1]); r = []
    for x in a:
        if not r or r[-1] != x: r.append(x)
    return f"{len(r)}\n{fmt(r)}"
add(26, "Remove Duplicates from Sorted Array", "remove-duplicates-from-sorted-array", "Easy",
    ["nums is sorted in non-decreasing order. Remove duplicates so each value appears once, keeping the relative order.",
     "Print k, the number of unique values, then on the next line print those k values."],
    "Line 1: n.\nLine 2: n sorted integers.", "Line 1: k.\nLine 2: the unique values.",
    ["3\n1 1 2", "10\n0 0 1 1 1 2 2 3 3 4", "1\n8", "4\n5 5 5 5", "6\n-3 -3 0 0 2 9"], rdup)

def msa(s):
    l = s.split("\n"); m, n = ints(l[0]); a = ints(l[1]); b = ints(l[2]); return fmt(sorted(a+b))
add(88, "Merge Sorted Array", "merge-sorted-array", "Easy",
    ["You get two sorted lists nums1 (m values) and nums2 (n values). Merge them into one sorted list and print it."],
    "Line 1: m and n.\nLine 2: m sorted integers.\nLine 3: n sorted integers.", "m + n integers separated by spaces.",
    ["3 3\n1 2 3\n2 5 6", "1 1\n1\n2", "2 3\n4 5\n1 2 3", "3 2\n-1 0 3\n-2 4", "2 2\n1 1\n1 1"], msa)

def plus(s):
    d = ints(s.split("\n")[1]); n = int("".join(map(str, d)))+1; return fmt(map(int, str(n)))
add(66, "Plus One", "plus-one", "Easy",
    ["A large integer is given as a list of digits, most significant digit first. Add one to it and print the resulting digits."],
    "Line 1: n.\nLine 2: n digits.", "The digits of the new number, separated by spaces.",
    ["3\n1 2 3", "4\n4 3 2 1", "1\n9", "3\n9 9 9", "4\n1 0 0 9"], plus)

def kad(s):
    a = ints(s.split("\n")[1]); best = cur = a[0]
    for x in a[1:]:
        cur = max(x, cur+x); best = max(best, cur)
    return str(best)
add(53, "Maximum Subarray", "maximum-subarray", "Medium",
    ["Find the contiguous subarray (at least one element) with the largest sum and print that sum."],
    "Line 1: n.\nLine 2: n integers.", "One integer.",
    ["9\n-2 1 -3 4 -1 2 1 -5 4", "1\n1", "5\n5 4 -1 7 8", "3\n-3 -1 -2", "6\n2 -1 2 -1 2 -10"], kad)

def pe(s):
    a = ints(s.split("\n")[1]); r = []
    for i in range(len(a)):
        p = 1
        for j, x in enumerate(a):
            if j != i: p *= x
        r.append(p)
    return fmt(r)
add(238, "Product of Array Except Self", "product-of-array-except-self", "Medium",
    ["Print a list answer where answer[i] is the product of all elements of nums except nums[i].",
     "Do it without using division, in O(n) time."],
    "Line 1: n.\nLine 2: n integers.", "n integers separated by spaces.",
    ["4\n1 2 3 4", "5\n-1 1 0 -3 3", "2\n5 7", "4\n0 0 2 3", "3\n2 -2 2"], pe)

def sc(s):
    a = ints(s.split("\n")[1]); return fmt(sorted(a))
add(75, "Sort Colors", "sort-colors", "Medium",
    ["nums contains only 0, 1 and 2. Sort it in place so equal values sit together in the order 0, 1, 2, then print it.",
     "Try to do it in one pass without using sort()."],
    "Line 1: n.\nLine 2: n values (0, 1 or 2).", "n integers separated by spaces.",
    ["6\n2 0 2 1 1 0", "3\n2 0 1", "1\n0", "5\n1 1 1 0 2", "7\n2 2 2 1 0 0 1"], sc)

def cw(s):
    a = ints(s.split("\n")[1]); l, r = 0, len(a)-1; best = 0
    while l < r:
        best = max(best, min(a[l], a[r])*(r-l))
        if a[l] < a[r]: l += 1
        else: r -= 1
    return str(best)
add(11, "Container With Most Water", "container-with-most-water", "Medium",
    ["height[i] is the height of a vertical line at position i. Pick two lines that, together with the x-axis, hold the most water.",
     "Print the maximum amount of water (width times the shorter height)."],
    "Line 1: n.\nLine 2: n heights.", "One integer.",
    ["9\n1 8 6 2 5 4 8 3 7", "2\n1 1", "4\n4 3 2 1", "5\n2 3 4 5 18", "6\n1 2 4 3 3 2"], cw)

# order: easy ladder first
order = [217, 1480, 485, 136, 169, 268, 1, 121, 283, 27, 26, 88, 66, 53, 238, 75, 11]
P.sort(key=lambda p: order.index(p["num"]))
tpl = (HERE / "template.html").read_text(encoding="utf-8")
data = json.dumps(P).replace("<", "\\u003c")
(HERE.parent / "index.html").write_text(tpl.replace("%%PROBLEMS%%", data), encoding="utf-8", newline="\n")
print(len(P), "problems")
