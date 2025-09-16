n = 4  # number of rows in the head (1, 3, 5, 7)

for row in range(1, n + 1):
    count = 2 * row - 1              # 1, 3, 5, 7 ...
    spaces = n - row                 # spaces before the first symbol
    for s in range(spaces):          # print spaces
        print(" ", end="")
    for c in range(count):           # print symbols
        print("^", end="")
    print()                     # new line

paces = n - 1                       # center the shaft
for i in range(2):                   # length of the shaft
    for s in range(paces):
      print(" ", end="")
    print("^")