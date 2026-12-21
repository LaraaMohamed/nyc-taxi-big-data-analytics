import sys

counts = {}
for line in sys.stdin:
    hour, value = line.strip().split("\t")
    counts[hour] = counts.get(hour, 0) + int(value)

for hour in sorted(counts):
    print(f"{hour}\t{counts[hour]}")
