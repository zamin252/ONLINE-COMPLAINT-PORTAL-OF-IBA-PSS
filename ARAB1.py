import os
import zipfile
import shutil
import base64

# Let's check what files are in the current working directory / environment
print("CWD files:", os.listdir('.'))
for root, dirs, files in os.walk('.'):
    if len(root.split(os.sep)) <= 3:
        print(root, files)