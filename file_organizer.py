import os



def file_organizer():
    files = [
        file for file in os.listdir(".")
        if os.path.isfile(os.path.join(".", file))
    ]

    for file in files:
        if file == os.path.basename(os.path.abspath(__file__)):
            continue

        if len(file.split(".")) == 1:
            os.makedirs("Other", exist_ok=True)
            os.rename(file, fr"Other\{file}")

        else:
            file_extension = file.split(".")[-1]
            os.makedirs(file_extension, exist_ok=True)
            os.rename(file, fr"{file_extension}\{file}")
