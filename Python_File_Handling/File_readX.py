
def main():
    try:
        fobj = open("Demo.txt","r")      #append
        print("File gets open")

        Data = fobj.read()        #purna read krnar karan sangitla nahi kiti parayt read karaycha

        print(Data)
        
        fobj.close()     #file open keli tr close pn kela pahijel

    except FileNotFoundError as fobj:
        print("file is not present in current directory")
    
if __name__ == "__main__":
    main()