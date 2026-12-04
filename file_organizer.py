import os
import sys



def file_organizer():
    files = [
        file for file in os.listdir(".")
        if os.path.isfile(os.path.join(".", file))
    ]

    if getattr(sys, "frozen", False):
        filename = os.path.basename(sys.executable)
    else:
        filename = os.path.basename(__file__)

    for file in files:
        if file == filename:
            continue

        if len(file.split(".")) == 1:
            os.makedirs("Other", exist_ok=True)
            os.rename(file, fr"Other\{file}")

        else:
            file_extension = file.split(".")[-1]
            os.makedirs(file_extension, exist_ok=True)
            os.rename(file, fr"{file_extension}\{file}")
