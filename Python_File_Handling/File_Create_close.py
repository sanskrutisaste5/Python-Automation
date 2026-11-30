
def main():
    try:
        fobj = open("Demo.txt","w")    
        print("File gets open")

        fobj.close()     #file open keli tr close pn kela pahijel

    except FileNotFoundError as fobj:
        print("file is not present in current directory")
    
if __name__ == "__main__":
    main()