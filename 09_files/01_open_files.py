###
# Open files with open()
###

# Open file in read mode
try:
    fp = open("testFile.txt", "r") # read mode
    print(fp.read())
    #fp.close()
except FileNotFoundError:
    print("Error - Please check the path.")

# Open file in write mode, w: writes at the beginning of the file.
fp = open("testFile.txt", "w") # write mode
fp.write("New line at the start")
fp = open("testFile.txt", "r")
print(fp.read())
#fp.close()

# Open file in append mode, a: writes at the end of the file.
fp = open("testFile.txt", "a") # append mode
fp.write("\nOther new line. Hello world!")
fp = open("testFile.txt", "r")
print(fp.read())
#fp.close() # Closing the file

# Create a new file with x mode, throws error if file already exists
try:
    # usign 'with' statement
    with open("sample_text.txt", "x") as fp:
        fp.write("Hello world!, this is a new file")
    fp = open("sample_text.txt")
    print(fp.read())
except FileExistsError:
    print("The file already exists")

fp.close()