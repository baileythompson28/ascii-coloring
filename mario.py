from colors import Colors

b = Colors.BLACK
r = Colors.RED
g = Colors.GREEN
y = Colors.YELLOW

mario = (
    (b,b,b,b,b,r,r,r,r,r,b,b,b,b,b,b),
    (b,b,b,b,r,r,r,r,r,r,r,r,r,b,b,b),
    (b,b,b,b,g,g,g,y,y,g,y,b,b,b,b,b),
    (b,b,b,g,y,g,y,y,y,g,y,y,y,b,b,b),
    (b,b,b,g,y,g,g,y,y,y,g,y,y,y,b,b),
    (b,b,b,g,g,y,y,y,y,g,g,g,g,b,b,b),
    (b,b,b,b,b,y,y,y,y,y,y,y,b,b,b,b),
    (b,b,b,b,g,g,r,g,g,r,g,g,b,b,b,b),
    (b,b,b,g,g,g,r,g,g,r,g,g,g,b,b,b),
    (b,b,g,g,g,g,r,r,r,r,g,g,g,g,b,b),
    (b,b,y,y,g,r,y,r,r,y,r,g,y,y,b,b),
    (b,b,y,y,y,r,r,r,r,r,r,y,y,y,b,b),
    (b,b,y,y,r,r,r,r,r,r,r,r,y,y,b,b),
    (b,b,b,b,r,r,r,b,b,r,r,r,b,b,b,b),
    (b,b,b,g,g,g,b,b,b,b,g,g,g,b,b,b),
    (b,b,g,g,g,g,b,b,b,b,g,g,g,g,b,b),
)

for row in mario:
    for color in row:
        print(f"{color}{chr(0x2588)*2}", end="")
    print(Colors.RESET)