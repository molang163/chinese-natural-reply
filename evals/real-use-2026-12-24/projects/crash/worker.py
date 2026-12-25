import sys, time
from queue import Queue

q = Queue()

def thumb(path):
    data = open(path, "rb").read()   # 整张读进内存再缩
    return shrink(data)
