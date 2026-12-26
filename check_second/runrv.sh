#!/bin/bash
# second method: previous reviewer's rv.cpp over [10^12, 4*10^12] in windows of 4e9 (resumable)
cd ~/w/236c; mkdir -p rvout
while pgrep -f run236.sh >/dev/null; do sleep 30; done
W=4000000000
for ((s=1000000000000; s<4000000000000; s+=W)); do f=rvout/w_$s.txt; [ -s $f.done ] && continue
  e=$((s+W-1)); ./rv $((s+1)) $e 4 21 > $f 2>&1 && echo ok > $f.done; done
