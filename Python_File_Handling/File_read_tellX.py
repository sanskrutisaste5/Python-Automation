
def main():
    try:
        fobj = open("Demo.txt","r")      #append
        print("File gets open")

        print("file offset is :",fobj.tell()) #0    #tell--> offest la kuthe aahes 

        Data = fobj.read(10)     
        print(Data)
        print("file offset is :",fobj.tell())  #10

        Data = fobj.read(10)      #aaj jeudha read karun zalay tya chya pudhacha read karaycha
        print(Data)
        print("file offset is :",fobj.tell())  #20

        fobj.close()     #file open keli tr close pn kela pahijel

    except FileNotFoundError as fobj:
        print("file is not present in current directory")
    
if __name__ == "__main__":
    main()


