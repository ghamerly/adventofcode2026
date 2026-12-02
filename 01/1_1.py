lines = list(map(int, open('1.in').readlines()))
f = sorted(set(lines), key=lambda x: lines.count(x))
print(f'part 1: {f[-1] * f[-2] * f[-3]}\npart 2: {f[0] * f[1] * f[2]}')
