with open("Sample1.txt") as f:
    cnt =0
    count = sum(1 for _ in f)
    words = f.read().split()
    for i in words:
        cnt += 1

print(count)
print(cnt)
