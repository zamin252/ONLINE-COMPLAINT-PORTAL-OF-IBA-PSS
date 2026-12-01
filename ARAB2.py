import os, shutil, zipfile

os.makedirs('ibapss-complaint-portal/assets', exist_ok=True)

# Copy the two uploaded images into assets/ with clean names
shutil.copy('input_file_0.png', 'ibapss-complaint-portal/assets/ibapss-crest.png')
shutil.copy('input_file_1.png', 'ibapss-complaint-portal/assets/sukkur-iba-logo.png')

# Also keep copies in root just in case or reference assets/
print("Assets copied:", os.listdir('ibapss-complaint-portal/assets'))