import os
from datetime import *
from userConfig import resumeFilePath as FILEPATH

def CheckForNewFile(oldContentsOfDir):
    contents = os.listdir(FILEPATH)
    newContentsOfDir = [f for f in contents if os.path.isfile(os.path.join(FILEPATH, f))]
    newContentsOfDir.sort(key=lambda f: os.path.getmtime(os.path.join(FILEPATH, f)))
    
    if(len(newContentsOfDir)>len(oldContentsOfDir)):
            newest_file = newContentsOfDir[-1]
            old_path = os.path.join(FILEPATH, newest_file)

            # Pick your new name
            new_name = "Padinha-Resume-"+ str(date.today())
            new_path = os.path.join(FILEPATH +"/", new_name)

            os.rename(old_path, new_path)