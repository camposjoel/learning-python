
# w mode overwrite existing content
# Write single line
fp = open("testFile.txt", "w")
fp.write("New line at the start")
fp = open("testFile.txt", "r")
print(fp.read())
fp.close()

# Write multiple lines
data = ["New York", "\nMexico City", "\nParis", "\nBogota", "\nMadrid"]
fp = open("testFile.txt", "w")
fp.writelines(data)
fp.close

fp = open("testFile.txt", "r")
print(fp.read())
fp.close()