
def main():
    try:
        open("Demo.txt","r")    #open karayche aahe demo.txt read krnay sathi, file nasel tr exception yeta
        print("File gets open")

    except FileNotFoundError as fobj:
        print("file is not present in current directory")
    
if __name__ == "__main__":
    main()