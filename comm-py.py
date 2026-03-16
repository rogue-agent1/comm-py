#!/usr/bin/env python3
"""Compare two sorted files line by line."""
import argparse
def main():
    p=argparse.ArgumentParser();p.add_argument("file1");p.add_argument("file2")
    p.add_argument("-1",dest="s1",action="store_true");p.add_argument("-2",dest="s2",action="store_true");p.add_argument("-3",dest="s3",action="store_true")
    a=p.parse_args();l1=set(open(a.file1).read().splitlines());l2=set(open(a.file2).read().splitlines())
    only1=l1-l2;only2=l2-l1;both=l1&l2
    if not a.s1:
        for l in sorted(only1): print(l)
    if not a.s2:
        for l in sorted(only2): print(f"\t{l}")
    if not a.s3:
        for l in sorted(both): print(f"\t\t{l}")
if __name__=="__main__": main()
