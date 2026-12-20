import glob,re
n=glob.glob('/input/*')[0]
open('/output/'+n[7:-2]+'out','w').write(str(sum(map(int,re.findall('took=(\d+)ms',open(n).read())))))