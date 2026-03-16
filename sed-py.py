#!/usr/bin/env python3
"""Sed-like stream editor."""
import re,sys,argparse
def main():
    p=argparse.ArgumentParser();p.add_argument("commands",nargs="+")
    p.add_argument("file",nargs="?");p.add_argument("-i","--in-place",action="store_true")
    a=p.parse_args();lines=(open(a.file) if a.file else sys.stdin).readlines();result=[]
    for line in lines:
        for cmd in a.commands:
            if cmd.startswith("s"):
                delim=cmd[1];parts=cmd[2:].split(delim)
                pat,repl=parts[0],parts[1];flags=parts[2] if len(parts)>2 else ""
                count=0 if "g" in flags else 1;f=re.IGNORECASE if "i" in flags else 0
                line=re.sub(pat,repl,line,count=count,flags=f)
            elif cmd.startswith("d"):
                pat=cmd[1:] if len(cmd)>1 else None
                if pat is None or re.search(pat,line): line=None;break
        if line is not None: result.append(line)
    output="".join(result)
    if a.in_place and a.file: open(a.file,"w").write(output)
    else: print(output,end="")
if __name__=="__main__": main()
