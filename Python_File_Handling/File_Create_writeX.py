
def main():
    try:
        fobj = open("Demo.txt","w")      #demo.txt bananar ani mg tyat lihila janar, aadhicha data overide hoto
        print("File gets open")

        fobj.write("Marvellous Infosystems")
        fobj.close()     #file open keli tr close pn kela pahijel

    except FileNotFoundError as fobj:
        print("file is not present in current directory")
    
if __name__ == "__main__":
    main()