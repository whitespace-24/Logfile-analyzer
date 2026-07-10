#!/usr/bin/env bash
start=$1
end=$2
input=$3
output=$4
#convert start and end time to no of seconds since unix epoch
start_time=$(date -d "$start" +%s)
end_time=$(date -d "$end" +%s)
sno=1
head -n 1 "$input" > "$output"
#loop to append lines which satisfy the condition
tail -n +2 "$input" | while IFS= read -r line; do
    file_time=$(echo "$line" | awk 'BEGIN{FS=","}{print $2 }')
    timestamp=$(date -d "$file_time" +%s 2>/dev/null)
    #replace old sr.no with new
    if [[ $timestamp -ge $start_time && $timestamp -le $end_time ]]; then
        echo "$line" | awk -v sno="$sno" 'BEGIN{FS=","; OFS=","}{
        $1 = sno
        print $0}'>>"$output"
        sno=$((sno+1))
   fi
done 
