cd "$(dirname "$0")/.."
DD="${VOYNICH_DATA_DIR:-../../data}"
for f in f1r f1v f56v f75r f75v f103r; do
  echo "$f ZL $(grep -c "^<$f\." $DD/ZL3b-n.txt) IT $(grep -c "^<$f\." $DD/IT2a-n.txt)"
done
grep '^<f75' $DD/ZL3b-n.txt
echo ====IT
grep '^<f75' $DD/IT2a-n.txt
