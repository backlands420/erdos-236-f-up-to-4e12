#!/bin/bash
cd ~/w/236c
for c in 1 2 3; do [ -s R_$c.done ] && continue; ./f236r ${c}000000000000 $((c+1))000000000000 > R_$c.txt 2> R_$c.err && echo ok > R_$c.done; done
