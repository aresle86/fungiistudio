#!/bin/zsh
# Cả bộ kiểm trước khi lên live, chia hai hàng chạy song song (chừng 15 tới 20 phút, đừng chạy thêm việc nặng cùng lúc).
#   (cd lp && python3 -m http.server 8777 --bind 127.0.0.1)   chạy nền trước
#   zsh cong.sh mv2_t206.html /thu/muc/tam
# Bản mới có bài kiểm riêng thì thêm vô một trong hai hàng dưới.
cd "$(dirname "$0")"; P=$1; R=$2; mkdir -p $R/u $R/hinh
N1=cho-ban,cho-chon,cho-lam,don-kho,so-kho,so-kho-o,kho-day,cho-mua; N2=so-kho-ke,so-kho-du-ke,bep-thieu,c-bep,loai-bep,bep-kem,say-chon
j(){ local n=$1; shift; "$@" > $R/$n.txt 2>&1; }
u(){ j ui$1_$3 node uicheck.js $P $R/u/$1_$3 $1 $2 $4; }
( u 390 844 a $N1; u 320 640 a $N1; u 820 1180 a $N1; u 1280 800 a $N1; j t201w node t201.js $P $R/hinh webkit; j t202w node t202.js $P $R/hinh webkit; j t200 node t200.js $P $R; j t198 node t198.js $P $R; j t191 node t191.js $P $R; j t193 node t193.js $P $R; j t195 node t195.js $P $R; j t197 node t197.js $P $R; j t205wa node t205.js $P $R/hinh webkit a; j t205wb node t205.js $P $R/hinh webkit b; j t204wa node t204.js $P $R/hinh webkit a; j t206w node t206.js $P $R/hinh webkit ) &
( u 390 844 b $N2; u 320 640 b $N2; u 820 1180 b $N2; u 1280 800 b $N2; j t201c node t201.js $P $R/hinh chromium; j t202c node t202.js $P $R/hinh chromium; j t203c node t203.js $P $R/hinh chromium; j t199 node t199.js $P $R; j t198k node t198k.js $P $R; j t192 node t192.js $P $R; j t194 node t194.js $P $R; j t196 node t196.js $P $R; j cay node tCay176.js $P; j t205ca node t205.js $P $R/hinh chromium a; j t205cb node t205.js $P $R/hinh chromium b; j t204wb node t204.js $P $R/hinh webkit b; j t206c node t206.js $P $R/hinh chromium ) &
wait; echo XONG
for f in $R/*.txt; do echo "$(basename $f .txt) · $(tail -1 $f | cut -c1-110)"; done
echo '--- chỗ sai:'; grep -n '^SAI\|TimeoutError' $R/*.txt | cut -c1-300
