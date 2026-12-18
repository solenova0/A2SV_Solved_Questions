n = int(input())
for _ in range(n):
    s = input()
    s = sorted(s)
    flag = True
    for i in range(1, len(s)):
        if ord(s[i]) - ord(s[i - 1]) != 1:
            flag = False
            break

    print("Yes" if flag else "No")
