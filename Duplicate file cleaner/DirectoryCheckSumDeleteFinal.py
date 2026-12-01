import sys      
import os         #walk
import hashlib      #checksum calculate karnya che functions aahet

def CalculateCheckSum(FileName):
    fobj = open(FileName,"rb")      #Binary mode is required because checksum works on bytes.  # read mode madhe binary madhe open honar,for checksum rb only
    hobj = hashlib.md5()             #hashli madhlay mds cha obj

    Buffer = fobj.read(1024)         #Reads 1024 bytes from the file.

    while(len(Buffer)>0):           #Continue until no data is left.
        hobj.update(Buffer)         #md5 cha object 
        Buffer = fobj.read(1024)      
    
    fobj.close()

    return hobj.hexdigest()      #Returns the checksum in hexadecimal format.   #32 byte cha number 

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
    # checksum : [list of files]
    
    for folderName, SubFolder, FileName in os.walk(DirectoryName):
        for fname in FileName:                          
            fname = os.path.join(folderName,fname)        #relative path , foldername aani file name ekatra hota

            CheckSum = CalculateCheckSum(fname)            #CalculateCheckSum get called jeudhya file aahet tevdya vela

            if CheckSum in Duplicate:
                Duplicate[CheckSum].append(fname)
            else:
                Duplicate[CheckSum] = [fname]

    return Duplicate         

def DeleteDuplicate(DirectoryName):
    MyDict = FindDuplicate(DirectoryName)

    Result = list(filter(lambda x : len(x) > 1, MyDict.values()))

    Count = 0
    TotalDeleted = 0

    for value in Result:
        for subvalue in value:
            Count = Count + 1
            if(Count > 1):
                os.remove(subvalue)
                TotalDeleted = TotalDeleted + 1
        Count = 0

    print("Total deleted files :",TotalDeleted)

def main():
    DeleteDuplicate("Test")    

if __name__ =="__main__":
    main()








