
import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    if H := re.search(r"^([1-9]|1[0-2])(?::([0-5][0-9]))?\s+(AM|PM)\s+to\s+([1-9]|1[0-2])(?::([0-5][0-9]))?\s+(AM|PM)$",s):
        h1,m1,t1,h2,m2,t2 = H.groups()
        if m1 is None :
            m1 = 0
        if m2 is None :
            m2 = 0
        hour1 ,min1 ,hour2,min2 = int(h1),int(m1),int(h2),int(m2)
        if t1 == "AM" and hour1== 12 :
            hour1 = 0
        if t1 == "PM" and hour1 != 12 :
            hour1 += 12
        if t2 == "AM" and hour2== 12 :
            hour2 = 0
        if t2== "PM" and hour2 != 12 :
            hour2 += 12
        return f'{hour1:02d}:{min1:02d} to {hour2:02d}:{min2:02d}'
    else:
        raise ValueError

if __name__ == "__main__":
    main()
