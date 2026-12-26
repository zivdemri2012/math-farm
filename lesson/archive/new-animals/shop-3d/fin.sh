cd /tmp/claude-0/s/158498998712/scratchpad/b3
v/bin/python hats1.py all 40 420 > f1.log 2>&1
v/bin/python hats2.py all 40 420 > f2.log 2>&1
v/bin/python items3.py med,cpd,jde,coi,whi,shl,acn,blf,fpk,fvi,fcr,hbr,hbo,hby,s_blu,s_nut,s_mat,s_tro,s_lem 40 320 > f3.log 2>&1
v/bin/python items3.py c_blu,c_nut,c_mat,c_tro,c_lem 48 640 > f4.log 2>&1
echo done > fin.done
