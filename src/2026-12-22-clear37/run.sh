python3 $1.py && for f in $(ls -t h/*.html | grep -v filled | head -${2:-40}); do echo $(basename $f); python3 /home/claude/fc1220/render2.py $f /home/claude/c37/r | tail -1; done
