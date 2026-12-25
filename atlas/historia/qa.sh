v=$1; f=$v/final.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration,bit_rate -of csv=p=0 $f
ffmpeg -hide_banner -i $f -map 0:a -af ebur128=peak=true,silencedetect=n=-50dB:d=1.2 -f null - 2>&1 | grep -E "I:|Peak:|silence_start" | tail -6
ffmpeg -hide_banner -skip_frame nokey -i $f -an -vf "scale=320:-1,blackdetect=d=0.5:pic_th=0.98" -f null - 2>&1 | grep black_start | head
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f | cut -d. -f1)
rm -f /tmp/q_*.jpg; for i in $(seq 0 23); do t=$((2 + i*(D-5)/23)); ffmpeg -y -v error -ss $t -i $f -frames:v 1 -vf scale=480:-1 /tmp/q_$(printf %02d $i).jpg; done
montage /tmp/q_*.jpg -tile 4x6 -geometry +2+2 t.jpg 2>/dev/null || python3 -c "
from PIL import Image,glob
" 
