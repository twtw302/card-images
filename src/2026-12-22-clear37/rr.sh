cd /home/claude/card-images/src/2026-12-22-clear37
python3 r12.py || exit 1
for s in senior-discounts-by-age 10-best needed-to employer-owes 100-groc 7-things house-bill kirkland-10 10-subs richest; do f=$(ls h/*$s*); echo $s $(python3 /home/claude/fc1220/render2.py $f /home/claude/c37/r | tail -1); done
cd /home/claude/c37/r; montage *senior-discounts-by-age*2.jpg *10-best*2.jpg *needed*2.jpg *employer*2.jpg *100-groc*2.jpg -tile 3x2 -geometry 1000x1250+6+6 ../g1.jpg; montage *7-things*2.jpg *house-bill*2.jpg *kirkland-10*2.jpg *10-subs*2.jpg *richest*2.jpg -tile 3x2 -geometry 1000x1250+6+6 ../g2.jpg
