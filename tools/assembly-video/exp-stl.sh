#!/bin/sh
# exp.sh dir out names...
d=$1;o=$2;shift 2; cd $d
printf '%s\n' "$@" | xargs -P3 -I{} sh -c "~/.cache/robocad . --body {} --stl $o/{}.stl >$o/{}.log 2>&1 || tail -n 3 $o/{}.log"
