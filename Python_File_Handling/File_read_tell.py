
def main():
    try:
        fobj = open("Demo.txt","r")      #append
        print("File gets open")

        print("file offset is :",fobj.tell())     #tell--> offest la kuthe aahes 

        Data = fobj.read(10)     

        print(Data)
        print("file offset is :",fobj.tell())

        fobj.close()     #file open keli tr close pn kela pahijel

    except FileNotFoundError as fobj:
        print("file is not present in current directory")
    
if __name__ == "__main__":
    main()


#File gets open
#file offset is : 0
#Marvellous
#file offset is : 10