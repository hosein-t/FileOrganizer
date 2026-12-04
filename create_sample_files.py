from random import choice



file_extensions = [
    ".txt",
    ".pdf",
    ".docx",
    ".xlsx",
    ".csv",
    ".jpg",
    ".png",
    ".mp3",
    ".mp4",
    ".zip",
    ""
]

def create_sample_files(count):
    for i in range(1, count + 1):
        name_file = f"sample-{i}{choice(file_extensions)}"

        with open(name_file, "w"):
            pass
