import sys      
import os         #walk
import hashlib      #checksum calculate karnya che functions aahet

def CalculateCheckSum(FileName):
    fobj = open(FileName,"rb")        # read mode madhe binary madhe open honar,for checksum rb only
    hobj = hashlib.md5()             #hashli madhlay mds cha obj

    Buffer = fobj.read(1000)       #mug 1000 byte read krtoy  ,buffer list madhe store zala

    while(len(Buffer)>0):
        hobj.update(Buffer)         #md5 cha object 
        Buffer = fobj.read(1000)      
    
    fobj.close()

    return hobj.hexdigest()         #32 byte cha number 

def main():
    Ret = CalculateCheckSum("Demo.txt")
    print("CheckSum of file is ",Ret)

if __name__ =="__main__":
    main()

#md 5 chya line aahet
#hobj = hashlib.md5()
#hobj.update(Buffer) 
#hobj.hexdigest()  

