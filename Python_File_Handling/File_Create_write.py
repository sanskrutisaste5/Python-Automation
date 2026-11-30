
def main():
    try:
        fobj = open("Demo.txt","w")      #demo.txt bananar ani mg tyat lihila janar
        print("File gets open")

        fobj.write("Jay Ganesh...")
        fobj.close()     #file open keli tr close pn kela pahijel

    except FileNotFoundError as fobj:
        print("file is not present in current directory")
    
if __name__ == "__main__":
    main()