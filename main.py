file=open("example.txt","w")
file.write("this is my first file handling programm")
file.close()

file=open("example.txt","r")
print("reading file content:")
print(file.read())
file.close()

file=open("example.txt","a")
file.write("this is an appended line\n")
file.close()