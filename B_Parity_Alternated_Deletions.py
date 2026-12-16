n = int(input())
a = list(map(int, input().split()))

even = []
odd = []

for x in a:
    if x % 2 == 0:
        even.append(x)
    else:
        odd.append(x)

even.sort()
odd.sort()

if abs(len(even) - len(odd)) <= 1:
    print(0)
elif len(even) > len(odd):
    print(sum(even[:len(even) - len(odd) - 1]))
else:
    print(sum(odd[:len(odd) - len(even) - 1]))
