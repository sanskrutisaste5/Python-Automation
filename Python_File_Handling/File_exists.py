import os          #saglay os chya methods aahet

def main():
    ret = os.path.exists("Demo.txt")  #os module madhe path class madhe exists method he sangnar true or false

    if(ret == True):
       print("file is present in current directory")
    else:
        print("there is no such file")

if __name__ == "__main__":
    main()