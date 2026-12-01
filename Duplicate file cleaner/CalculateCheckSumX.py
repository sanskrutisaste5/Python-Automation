import sys      
import os
import hashlib      #checksum calculate karnya che functions aahet

def CalculateCheckSum(FileName):
    fobj = open(FileName,"rb")        # read mode madhe binary madhe open honar
    hobj = hashlib.md5()

    Buffer = fobj.read(1000)       # 1000 byte read krtoy

    while(len(Buffer)>0):
        hobj.update(Buffer)
        Buffer = fobj.read(1000) 
    
    fobj.close()

    return hobj.hexdigest()

def main():
    Ret = CalculateCheckSum("DemoX.txt")
    print("CheckSum of file is ",Ret)

if __name__ =="__main__":
    main()