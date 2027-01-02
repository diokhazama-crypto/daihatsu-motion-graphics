#!/bin/bash
# grade.sh nama.. : grading foto f/ -> f/g_
S=${KERJA:-/tmp/grogot}; G=$(cat $(git rev-parse --show-toplevel)/drone/grogot/grade.txt); for n in "$@"; do ffmpeg -y -loglevel error -i $S/f/$n.jpg -vf "${G/scale=1080:1920:flags=lanczos,/}" -q:v 2 $S/f/g_$n.jpg; done
