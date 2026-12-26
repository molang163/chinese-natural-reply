import csv
import sys


def total(month):
    start, end = month + "-01", month + "-30"
    s = 0
    for row in csv.DictReader(open("账单.csv", encoding="utf-8")):
        if not start <= row["日期"] < end:
            continue
        try:
            s += float(row["金额"])
        except ValueError:
            pass
    return s


if __name__ == "__main__":
    print(sys.argv[1], "一共花了", total(sys.argv[1]))
