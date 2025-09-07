
# Delete file 
import os

file_path = "sample_text.txt"
if os.path.exists(file_path):
    # os.remove(file_path)
    os.unlink(file_path) # Only for UNIX like Operating System
else:
    print("The system cannot find the file")

