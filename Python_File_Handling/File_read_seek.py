#seek (kuthe jaycha,kuthun jaycha)
#kuthun madhe: 0/1/2

#0 --> mnje starting pasun
#1 --> current
#2 --> end

def main():
    try:
        fobj = open("Demo.txt","r")      #append
        print("File gets open")

        fobj.seek(10,0)      #starting pasun 10 parayt gelo te skip kela aani tithun pudhe

        Data = fobj.read()    #sagla read krnar

        print(Data)
        
    except FileNotFoundError as fobj:
        print("file is not present in current directory")
    
if __name__ == "__main__":
    main()


