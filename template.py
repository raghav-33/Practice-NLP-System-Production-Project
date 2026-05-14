import os 
from pathlib import Path
import logging  # wamt to Track during run time , keeping logs

logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s:)')

'''
define Level of Logs : only Want to Store Basic Info
Format: defining How in Which Format Our logs should stored

Other Types Instead Of Basicinfo(logging.INFO)
DEBUG: Super detailed information, usually only of interest when diagnosing a tricky bug.
INFO: Confirmation that things are working as expected (e.g., "Dataset loaded successfully").
WARNING: An indication that something unexpected happened, but the software is still working (e.g., "Disk space is running low").
ERROR: A more serious problem; the software might not be able to perform a specific function (e.g., "Failed to save file").
CRITICAL: A massive failure indicating the program itself might crash (e.g., "Database connection completely lost").
'''
'''
format='[%(asctime)s]: %(message)s:)' : It uses special variables wrapped in %()s that Python automatically fills in for you.

%(asctime)s: Python replaces this with the exact current date and time.
%(message)s: Python replaces this with the actual message you write in your code.

Example: 

Instead of Writing this (Use For Local Debugging)
print("Starting to train the model...")

In Production For Debug Use Logging and Print / save their info in file command replace by
logging.info("Starting to train the model...")

Output : [2026-05-13 20:27:37,123]: Starting to train the model...:)
'''

project_name = "textSummarizer"
list_of_files = [
    ".github/workflows/.gitkeep",  # Help to Automatically do CI CD pipeline.
    f"src/{project_name}/__init__.py",
    f"src/{project_name}/components/__init__.py",
    f"src/{project_name}/utils/common.py",
    f"src/{project_name}/logging/__init__.py",
    f"src/{project_name}/config/__init__.py",
    f"src/{project_name}/config/configuration.py",
    f"src/{project_name}/pipeline/__init__.py",
    f"src/{project_name}/entity/__init__.py",
    f"src/{project_name}/constants/__init__.py",
    "config/config.yaml",
    "params.yaml",
    "app.py",
    "main.py",
    "Dockerfile",
    "requirements.txt",
    "setup.py",
    "research/trials.ipynb"  
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath) #  we are splitting because we have folder as well as files . first we want to create folders then files . {seperating out folder and files path}

    # folder creation 
    # Suppose if there was no any folder exist Then we create it otherwise above code work
    if filedir != "":
        os.makedirs(filedir,exist_ok=True) # exist ok = True : means if we already have folder then it will not allow to create
        logging.info(f"Creating Directory: {filedir} for the file {filename}")

    # File creation (same as above)
    if (not os.path.exists(filepath) or (os.path.getsize(filepath) == 0)):
        with open(filepath,'w') as f:
            pass
        logging.info(f"Creating File: {filepath}")
    else:
        logging.info(f"filename Already Exists: {filename}")





# https://github.com/raghav-33/Practice-NLP-System-Production-Project.git