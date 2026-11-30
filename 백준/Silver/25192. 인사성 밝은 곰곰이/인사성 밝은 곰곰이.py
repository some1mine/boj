n = int(input());ans = 0; s = set()
for _ in range(n):
    name = input()
    if name == 'ENTER': s.clear()
    elif name not in s:
        ans += 1; s.add(name)
print(ans)