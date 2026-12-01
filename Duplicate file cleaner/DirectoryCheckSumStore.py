import sys      
import os         #walk
import hashlib      #checksum calculate karnya che functions aahet

def CalculateCheckSum(FileName):
    fobj = open(FileName,"rb")        # read mode madhe binary madhe open honar,for checksum rb only
    hobj = hashlib.md5()             #hashli madhlay mds cha obj

    Buffer = fobj.read(1024)      

    while(len(Buffer)>0):
        hobj.update(Buffer)         #md5 cha object 
        Buffer = fobj.read(1024)      
    
    fobj.close()

    return hobj.hexdigest()         #32 byte cha number 

def FindDuplicate(DirectoryName):
    Ret = False

    Ret = os.path.exists(DirectoryName)        #path aahe ka bagaycha

    if Ret == False:
        print("Path is invalid")
        return                #find duplicate madhun baher padel

    Ret = os.path.isdir(DirectoryName)      #directory aahe ka bagaych

    if Ret == False:
        print("It is not Directory")

    Duplicate = {}       #dictonary use karaychi aahe mahanun

    Unique = 0
    Same = 0

    for folderName, SubFolder, FileName in os.walk(DirectoryName):
        for fname in FileName:                          
            fname = os.path.join(folderName,fname)        #relative path , foldername aani file name ekatra hota

            CheckSum = CalculateCheckSum(fname)            #CalculateCheckSum get called jeudhya file aahet tevdya vela

            print(f"{fname} : {CheckSum}")

            if CheckSum in Duplicate:
                Same = Same + 1
                Duplicate[CheckSum].append(fname)
            else:
                Unique = Unique + 1
                Duplicate[CheckSum] = [fname]

    print("Unique files found :",Unique)
    print("Duplicate files found :",Same)

def main():
    FindDuplicate("Test")        #Test he naav directory name madhe jail

if __name__ =="__main__":
    main()



#Test\CalculateCheckSum.py : a2506d34aa8fff742f35d071bd9cff0b
#Test\CalculateCheckSumFinal.py : 9129d549c4daa4f88ec13e18dc1fbe88
#Test\DirectoryCheckSum.py : 5c0870ba86514386ba61c755dd4df819




