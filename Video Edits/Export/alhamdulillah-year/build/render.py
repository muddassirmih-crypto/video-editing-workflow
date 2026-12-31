import sys,cv2,os
cv2.setNumThreads(1)
from multiprocessing import Pool
from compose import *
S=int(sys.argv[1]);D=f"out{S}";os.makedirs(D,exist_ok=True)
def job(i):
    p=f"{D}/{i:04d}.png"
    if not os.path.exists(p):cv2.imwrite(p+".t.png",cv2.cvtColor(frame(i,S),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_PNG_COMPRESSION,1]);os.rename(p+".t.png",p)
if __name__=="__main__":
    with Pool(4) as P:P.map(job,range(len(T)),chunksize=4)
    print("DONE")
