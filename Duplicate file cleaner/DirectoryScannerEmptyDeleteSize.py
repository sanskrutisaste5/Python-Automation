#sizes print hotat yet aani relative path
import os
import sys 
import time    
import schedule

def DirectoryScanner(DirectoryPath = "Marvellous"):
    Border = "-"*40
    
    timestamp = time.ctime()
    LogFileName = "Marvellous%s.log"%(timestamp) 
    LogFileName = LogFileName.replace(" ","_")   #replace -->ky kadun ky takaych
    LogFileName = LogFileName.replace(":","_")   

    Ret = False

    Ret = os.path.exists(DirectoryPath)   #naav exist krte ka nahi

    if(Ret == False):
        print("Marvellous Automation Error : There is no such directory with name",DirectoryPath)  
        return
    
    Ret = os.path.isdir(DirectoryPath)     #directory aahe ki nahi check krnar

    if(Ret == False):
        print("Marvellous Automation Error : It is not a directory with name",DirectoryPath)
        return        #baher padayla lagel mahanun return lihila

    print("Log file gets created with name:",LogFileName)
    
    fobj = open(LogFileName,"w") 
    fobj.write(Border+"\n")
    fobj.write("Marvellous Automation Script \n") #file madhe write krnar
    fobj.write(Border+"\n\n")

    fobj.write(" Files from the directory are :\n\n") #file madhe write krnar
    fobj.write(Border+"\n")

    for FolderName,SubFolder,FileName in os.walk(DirectoryPath):
        for fname in FileName:
            fname = os.path.join(FolderName,fname)
            fobj.write(fname+"\n")   #\n ne ek ek line khali yeil

            print(f"File Name {fname} :{os.path.getsize(fname)}bytes")
    
    fobj.write(Border+"\n")
    fobj.write("Log file gets created at :"+timestamp)
    fobj.write("\n"+Border+"\n")

    fobj.close()

def main():
    Border = "-"*40      
    print(Border)
    print("Marvellous Automation Script")
    print(Border)

    if(len(sys.argv)==2):

        if (sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("This automation script is used to travel the directory")
            print("for better usuage please check --u flag")

        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("Please execute the script as ")
            print("python FileName.py DirectoryName")
            print("DirectoryName should be absolute path")

        else:
          
          #schedule.every(1).minute.do(DirectoryScanner,sys.argv[1])
          DirectoryScanner(sys.argv[1])

         # while True:
         #     schedule.run_pending()
          #    time.sleep(1)
            
    else:
        print("invalid parameter")
        print("please use --h or --u for more info")

    print(Border)
    print("Thankyou for using Marvellous Automation Script")
    print(Border)
    
if __name__ =="__main__":
    main()

