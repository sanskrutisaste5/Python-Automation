#python automation.py --h
#python automation.py --u
#python automation.py marvellous

import sys     

def main():

    if(len(sys.argv)==2):
        if (sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("Help")
        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("Usage")
        else:
            DirectoryName = sys.argv[1]
            print("Directory name is:",DirectoryName)
    else:
        print("invalid parameter")
        print("please use --h or --u for more info")

if __name__ =="__main__":
    main()

#--h help pahijel
#--u usuage pahijel
