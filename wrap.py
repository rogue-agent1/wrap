#!/usr/bin/env python3
"""wrap - Word-wrap text to specified width. Zero deps."""
import sys,textwrap
def main():
    width=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdigit() else 80
    files=[a for a in sys.argv[1:] if not a.isdigit()]
    src=open(files[0]) if files else sys.stdin
    for line in src:
        if line.strip():print(textwrap.fill(line.strip(),width))
        else:print()
if __name__=='__main__':main()
