import random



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
    duplicate_file = 1

    for _ in range(count):
        name_file = f"sample-{duplicate_file}{random.choice(file_extensions)}"

        duplicate_file += 1

        with open(name_file, "w", encoding="utf-8"):
            continue
