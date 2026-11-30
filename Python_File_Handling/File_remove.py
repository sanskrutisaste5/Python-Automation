import os          #saglay os chya methods aahet

def main():
    try:
        #fobj.remove() ---> not applicable

        os.remove("Demo.txt")    #os navachya module madhe remove method aahe 

    except FileNotFoundError as fobj:
        print("file is not present in current directory")
    
if __name__ == "__main__":
    main()