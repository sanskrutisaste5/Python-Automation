
def main():
    try:
        open("Demo.txt","w")    #open karayche aahe demo.txt create krnay sathi,nasel tr create hote , asel tr no
        print("File gets open")

    except FileNotFoundError as fobj:
        print("file is not present in current directory")
    
if __name__ == "__main__":
    main()