from FileOrganizer.window import CreateWindow
from FileOrganizer.widgets import CreateWidgets



def main():
    window = CreateWindow()
    window = window.return_root()
    CreateWidgets(window)

    return window



if __name__ == "__main__":
    root = main()
    root.mainloop()