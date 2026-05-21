from pathlib import Path

def readFileandFolder():
    path=Path('')
    items=list(path.rglob('*'))
    for i,items in enumerate(items):
        print(f"{i+1}: {items}")
    
def createfile():
    try:
        readFileandFolder()
        name=input("Enter your file name: ")
        new_P=Path(name)
        if not new_P.exists():
            with open(new_P,"w") as fs:
                data=input("what you want to write in this file: ")
                fs.write(data)

            print("File Created Sucessfully")
        else:
            print("File Created Sucessfully")
    except Exception as err:
        print(f"An error occured as {err}")
    


def readfile():
    try:
        
        readFileandFolder()
        name=input("Write the file name what you want to read: ")
        p=Path(name)
        if p.exists and p.is_file:
            with open(p,"r") as fs:
                data=fs.read()
                print(data)
            print("readed successfully")
        else:
            print("The file does not exists")
    except Exception as e:
        print(f"An error ocured as {e}")

 
def updatefile():
    try:
        readFileandFolder()
        name=input("Enter The File Name what you want to update: ")
        p=Path(name)
        if p.exists() and p.is_file():
            print("press 1 for changing the name of your file ")
            print("press 2 for overwriting the data of your file")
            print("press 3 for apending some content in your file")
            
            res=int(input("tell your response: "))
            
            if res == 1:
                name2=input("tell your new file name: ")
                p=Path(name2)
                p.rename(2)
                
            if res ==2: 
                with open(p,'a') as fs:
                    data=input("tell what you want to overwriting the data of your file")
                    fs.write(data)
                    
            if res ==3:
                with open(p,'a') as fs:
                    data("tell what you want to apending some content of your file")
                    fs.write(" "+data)
    except Exception as e:
        print(f"An error occure as {e}")
     
 
def deletefile():
    try:
         readFileandFolder()
         name=input("Enter the file name what you want to delete")
         p=Path(name)
         if p.exists() and p.is_file():
             p.unlink()
             # os.remove(p)  // import os for doing that
             print("File delete successfully")
         else:
             print("No such file exists")    
         
    except Exception as e:
        print(f"An error occured as {e}")
        
         
 

print("press 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for delete a file")


check=int(input("please tell your reaponse: "))

if check == 1:
    createfile()
    
if check == 2:
    readfile()
    
if check == 3:
    updatefile()
    
if check == 4:
    deletefile()
