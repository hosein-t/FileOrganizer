from customtkinter import CTkLabel
from tkinter import PhotoImage, Button
from FileOrganizer.path_utils import get_asset



def create_tutorial_widgets(animate_out, video_frame, player):
    CTkLabel(
        video_frame,
        text='"Organize Files" button:',
        bg_color="black",
        font=("Segoe UI", 17, "bold")
    ).place(x=150, y=60)

    CTkLabel(
        video_frame,
        text="\n".join((
            "Make sure to cut the application's .exe file and move it to the folder",
            "you want to organize before clicking this button. A separate folder",
            "will be created for each file extension, and all files will be",
            "automatically sorted into their corresponding folders."
        )),
        bg_color="black",
        font=("Segoe UI", 13),
        anchor="w",
        justify="left"
    ).place(x=130, y=100)

    CTkLabel(
        video_frame,
        text='"Generate Sample Files for Testing" button:',
        bg_color="black",
        font=("Segoe UI", 17, "bold")
    ).place(x=150, y=190)

    CTkLabel(
        video_frame,
        text="\n".join((
            "Make sure to cut the application's .exe file and move it to the folder",
            "you want to organize before clicking this button. The application",
            "will generate the specified number of sample files with different",
            "extensions, allowing you to test the Organize Files feature."
        )),
        bg_color="black",
        font=("Segoe UI", 13),
        anchor="w",
        justify="left"
    ).place(x=130, y=230)

    img = PhotoImage(file=get_asset("back_button.svg"))

    button = Button(
        video_frame,
        text="",
        image=img,
        bd=0,
        highlightthickness=0,
        bg="#310040",
        activebackground="#310040",
        cursor="hand2",
        command=lambda: animate_out(video_frame, player)
    )

    button.place(x=20, y=20)
    button.image = img