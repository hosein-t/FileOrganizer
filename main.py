from FileOrganizer.window import CreateWindow



def main():
    window = CreateWindow()
    window = window.return_root()

    return window



if __name__ == "__main__":
    root = main()
    root.mainloop()