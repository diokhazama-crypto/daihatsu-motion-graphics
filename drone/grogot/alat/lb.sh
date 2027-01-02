#!/bin/bash
# lb.sh keluar nama.. : grading lalu lembar
S=${KERJA:-/tmp/grogot}; o=$1; shift; $(git rev-parse --show-toplevel)/drone/grogot/alat/grade.sh "$@"; cd $S/f; python3 - $o "$@" <<'P'
import sys; from PIL import Image
I=[Image.open(f'g_{n}.jpg') for n in sys.argv[2:]]; w,h=I[0].size; c=min(len(I),5); o=Image.new('RGB',(w*c,h*((len(I)+c-1)//c)))
for k,i in enumerate(I): o.paste(i,(k%c*w,k//c*h))
o.save(sys.argv[1]+'.jpg',quality=92)
P
