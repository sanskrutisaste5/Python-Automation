
import sys     

def main():
    print("----------------------------------")
    print("Marvellous Automation Script")
    print("----------------------------------")

    if(len(sys.argv)==2):

        if (sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("This automation script is used to travel the directory")
            print("for better usuage please check --u flag")

        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("Please execute the script as ")
            print("python FileName.py DirectoryName")
            print("DirectoryName should be absolute path")

        else:
            DirectoryName = sys.argv[1]
            print("Directory name is:",DirectoryName)

    else:
        print("invalid parameter")
        print("please use --h or --u for more info")

    print("----------------------------------")
    print("Thankyou for using Marvellous Automation Script")
    print("----------------------------------")
if __name__ =="__main__":
    main()

