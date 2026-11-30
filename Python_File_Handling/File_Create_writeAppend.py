
def main():
    try:
        fobj = open("Demo.txt","a")      #append
        print("File gets open")

        fobj.write(" Pune Maharashtra")
        fobj.close()     #file open keli tr close pn kela pahijel

    except FileNotFoundError as fobj:
        print("file is not present in current directory")
    
if __name__ == "__main__":
    main()