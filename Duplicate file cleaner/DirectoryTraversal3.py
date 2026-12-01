import os

def main():
    for FolderName,SubFolder, FileName in os.walk("Marvellous"):
        print("folder name :",FolderName)

        for subf in SubFolder:
            print("subfolder name :",subf)

        for fname in FileName:
            print("file name :",fname)
        
if __name__ == "__main__":
    main()