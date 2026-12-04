from customtkinter import CTk
from tkinter_videoplayer import VideoPlayer
from FileOrganizer.path_utils import get_asset



class CreateWindow:
    def __init__(self):
        self.root = None
        self.player = None

        self.create_window()
        self.change_background()

    def create_window(self):
        self.root = CTk()
        self.root.title("File Organizer")
        self.root.iconbitmap(get_asset("icon.ico"))
        self.root.resizable(width=False, height=False)

        x = (self.root.winfo_screenwidth() - 640) // 2
        y = (self.root.winfo_screenheight() - 360) // 2

        self.root.geometry(f"640x360+{x}+{y - 100}")
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def change_background(self):
        self.player = VideoPlayer(
            self.root,
            video_path=get_asset("background.mp4"),
            width=640,
            height=360,
            autoplay=True,
            loop=True,
            controls=False
        )

        self.player.frame.place(x=0, y=0, relwidth=1, relheight=1)

    def on_close(self):
        if self.player:
            self.player.stop()

        self.root.destroy()

    def return_root(self):
        return self.root
