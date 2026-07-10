#!/usr/bin/env bash
log_file=$1
if [[ $log_file != *.log ]]; then
    echo "notlog"
    exit 1
fi
csv_file="${log_file%.*}.csv"

awk -v CSV="$csv_file" '
BEGIN {
    print "LineId,Time,Level,Content,EventId,EventTemplate" > CSV
    lineid = 1
} 

{
    if ($0 ~ /^\[[^]]+\] \[[^]]+\] .*/) {
        # Extract time 
        time = substr($0, 2)
        time = substr(time, 1, index(time, "]")-1)
        remaining = substr($0, length(time)+4)
        
        # Extract level 
        level = substr(remaining, 2)
        level = substr(level, 1, index(level, "]")-1)
        remaining = substr(remaining, length(level)+4)
        
        # Remaining is content
        content = remaining
        sub(/^[ \t]+/, "", content)  # Remove leading spaces
        sub(/[ \t]+$/, "", content)  # Remove trailing spaces

        # Event pattern matching
        eventid = ""
        eventtemplate = ""
        
        if (content ~ /jk2_init\(\) Found child [0-9]+ in scoreboard slot [0-9]+/) {
            eventid = "E1"
            eventtemplate = "jk2_init() Found child <> in scoreboard slot <>"
        }
        else if (content ~ /workerEnv.init\(\) ok/) {
            eventid = "E2"
            eventtemplate = "workerEnv.init() ok <*>"
        }
        else if (content ~ /mod_jk child workerEnv in error state/) {
            eventid = "E3"
            eventtemplate = "mod_jk child workerEnv in error state <*>"
        }
        else if (content ~ /Directory index forbidden by rule:/) {
            eventid = "E4"
            eventtemplate = "[client <>] Directory index forbidden by rule: <>"
        }
        else if (content ~ /jk2_init\(\) Can.t find child [0-9]+ in scoreboard/) {
            eventid = "E5"
            eventtemplate = "jk2_init() Can.t find child <*> in scoreboard"
        }
        else if (content ~ /mod_jk child init/) {
            eventid = "E6"
            eventtemplate = "mod_jk child init <> <>"
        }

        #  special characters
        gsub(/[\r\n\t]/, "", content)
       
        
        printf "%d,%s,%s,%s,%s,%s\n", 
            lineid++, time, level, content, eventid, eventtemplate >> CSV
    }
    else {
        print "invalid"
        exit 1
    }
}' "$log_file" || { rm -f "$csv_file"; exit 1; }