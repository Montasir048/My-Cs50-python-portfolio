import random
import sys
from pyfiglet import Figlet
figlet = Figlet()
a = figlet.getFonts()
if sys.argv[1:]:
    if sys.argv[1] not in ["-f","--font"]:
        sys.exit("Invalid usage")
    if sys.argv[2:]:
        f = sys.argv[2]
        if f in a :
            figlet.setFont(font=f)
            s = input("Input: ")
            print(f"Output:\n{figlet.renderText(s)}")
        else:
            sys.exit("Invalid usage")
    else:
        sys.exit("Invalid usage")
else :
    f = figlet.setFont(font=random.choice(a))
    s = input("Input: ")
    print(f"Output:\n{figlet.renderText(s)}")
