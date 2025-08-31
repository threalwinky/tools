import sys

if (len(sys.argv) < 2):
    print("require string argument")

s = sys.argv[1]

arr = [f"chr({ord(i)})" for i in s]

print("+".join(arr))