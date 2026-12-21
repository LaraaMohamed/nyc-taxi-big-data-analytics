import sys

# Cleaned CSV (no header): column index 23 is pickup_hour
for line in sys.stdin:
    fields = line.strip().split(",")
    if len(fields) > 23 and fields[23].isdigit():
        print(f"{int(fields[23]):02d}\t1")
