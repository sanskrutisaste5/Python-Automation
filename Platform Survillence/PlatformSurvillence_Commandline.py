#python ProcessSurvillance.py 2 MarvellousLog

#python ProcessSurvillance.py timeinterval foldername
#            0                    1           2
#len(sys.argv)  --> 3
#python ProcessSurvillance.py --h
#python ProcessSurvillance.py --u
#len(sys.argv)     -->2

import psutil
import sys
import os

def main():
    Border = "-"*50
    print(Border)
    print("---Marvellous Platform Survillance System---")
    print(Border)

    #--h and --u handling
    if(len(sys.argv)==2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("This Automation Script is used to perform")
            print("1: It fetch the information of running processes")
            print("2: It fetch information about the primary storage as RAM")
            print("3: It fetch the information about the secondary storage as HDD")
            print("4: It fetch the information about the microprocessor")
            print("5: It gets auto scheduled periodically")
            print("6: It maintains all records into log files")
            print("7: It sends the log files through mail periodically")

        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("Use the Automation Script as :")
            print(f"python {sys.argv[0]} Time_Interval Folder_Name")
            print("Time_Interval: Time in minutes for periodic execution")
            print("Folder_Name : Name of folder for the log file creation")
        else:
            print("Unable to proceed as there is no matching argument")
            print("Please use --h or --u flag for getting more details")

    #Actual project code
    elif(len(sys.argv)==3):
        pass

    else:                                #argument chya count cha aahe
        print("Invalid number of arguments")
        print("Unable to proceed as arguments are not matching")
        print("Please use --h or --u flag for getting more details")

    print(Border)
    print("Thank You for using our Automation System")
    print(Border)

if __name__ =="__main__":
    main()