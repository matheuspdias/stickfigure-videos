cd /home/claude/rev/test/reverse-engineer-video/work/tunel; mkdir -p partes;
while read n a b; do [ -f partes/$n.ok ] && continue; for k in 1 2 3; do node ../../scripts/render.cjs src partes/$n.mp4 --start $a --end $b --fps 24 --workers 2 --size 1920x1080 > partes/$n.log 2>&1 && grep -q "done:" partes/$n.log && touch partes/$n.ok && break; done; done < lista.txt; echo fim > partes/fim
