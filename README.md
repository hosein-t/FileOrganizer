# FileOrganizer

A simple and user-friendly desktop application built with Python that automatically organizes files into folders based on their file extensions.

## Features

- **Automatic File Organization:** Sorts files into separate folders based on their extensions.
- **Support for Extensionless Files:** Moves files without extensions into the `Other` folder.
- **Sample File Generator:** Creates sample files for testing the organization process.
- **User-Friendly Interface:** Provides a clean and intuitive graphical interface.

## Technologies Used

- Python
- Tkinter
- CustomTkinter
- Pillow
- tkinter-videoplayer
- CTkMessagebox

## Requirements

- Python 3.15 or later

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/hosein-t/FileOrganizer.git
   ```

2. Navigate to the project directory:

   ```bash
   cd FileOrganizer
   ```

3. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Move the executable file (`FileOrganizer.exe`) into the folder you want to organize.** Cut the file and paste it into the target folder.

2. Run `FileOrganizer.exe` from that folder.

3. Click **Organize Files** to start organizing the files.

4. Use **Generate Sample Files for Testing** to create sample files and test the application.

## Project Structure

```text
FileOrganizer/
├── assets/
├── views/
│   ├── create_sample_files_view.py
│   └── tutorial_view.py
├── __init__.py
├── create_sample_files.py
├── file_organizer.py
├── main.py
├── path_utils.py
├── widgets.py
├── window.py
└── requirements.txt
```

## Author

**hosein-t**

GitHub: [@hosein-t](https://github.com/hosein-t)
