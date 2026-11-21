from tkinter import PhotoImage, Button
from customtkinter import CTkButton, CTkFrame, CTkLabel
from tkinter_videoplayer import VideoPlayer
from CTkMessagebox import CTkMessagebox
from FileOrganizer.path_utils import get_asset



class CreateWidgets:
    def __init__(self, master):
        self.master = master
        self.player = None
        self.video_frame = None

        self.setup_buttons()

    def setup_buttons(self):
        self.create_button("Organize Files", 170, 115)
        self.create_button("How It Works?", 330, 115, command=self.education)
        self.create_button("Generate Sample Files for Testing", 170, 175, width=310)

    def create_button(self, text, x, y, width=150, command=None):
        button = CTkButton(
            self.master,
            text=text,
            width=width,
            height=50,
            font=("Segoe UI", 14, "bold"),
            fg_color="#123A83",
            bg_color="#00113f",
            hover_color="#1C50A5",
            text_color="#FFFFFF",
            border_width=1,
            border_color="#3979D6",
            corner_radius=12,
            cursor="hand2",
            command=command
        )
        button.place(x=x, y=y)

    def create_messagebox(self):
        msg = CTkMessagebox(
            master=self.master,
            title="Important Notice",
            message=(
                "   Before using this application, please read\n"
                "   the 'How It Works?' section carefully.\n\n"
                "   Incorrect usage may result in files being\n"
                "   moved incorrectly or important data\n"
                "   being lost."
            ),
            icon="warning",
            option_1="I'll Go Read It",
            option_2="I'm Ready — Let's Start!",
            button_color="#123A83",
            button_hover_color="#1C50A5",
            button_text_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#3979D6",
            width=505,
            height=220,
            font=("Segoe UI", 13),
            header=False
        )

        if msg.get == "I'll Go Read It":
            return False
        return True

    def education(self):
        self.video_frame = CTkFrame(self.master, width=640, height=360)
        self.video_frame.place(y=360)

        self.player = VideoPlayer(
            self.video_frame,
            video_path=get_asset("education.mp4"),
            width=640,
            height=360,
            autoplay=False,
            loop=True,
            controls=False
        )

        self.player.frame.place(x=0, y=0, relwidth=1, relheight=1)

        self.animate_in(self.video_frame, self.player)
        self.creating_education_widgets()

    def animate_in(self, frame, video, step=0):
        duration = 350
        steps = 20

        if step > steps:
            video.play()
            return

        y = 360 - (360 * step / steps)

        frame.place_configure(y=int(y))

        self.master.after(duration // steps, lambda: self.animate_in(frame, video, step + 1))

    def animate_out(self, frame, video, step=0):
        duration = 350
        steps = 20

        if step > steps:
            video.stop()
            frame.destroy()

            return

        y = 360 * step / steps

        frame.place_configure(y=int(y))

        self.master.after(duration // steps, lambda: self.animate_out(frame, video, step + 1))

    def creating_education_widgets(self):
        CTkLabel(
            self.video_frame,
            text='"Organize Files" button:',
            bg_color="black",
            font=("Segoe UI", 17, "bold")
        ).place(x=150, y=60)

        CTkLabel(
            self.video_frame,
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
            self.video_frame,
            text='"Generate Sample Files for Testing" button:',
            bg_color="black",
            font=("Segoe UI", 17, "bold")
        ).place(x=150, y=190)

        CTkLabel(
            self.video_frame,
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
            self.video_frame,
            text="",
            image=img,
            bd=0,
            highlightthickness=0,
            bg="#310040",
            activebackground="#310040",
            cursor="hand2",
            command=lambda: self.animate_out(self.video_frame, self.player),
        )

        button.place(x=20, y=20)
        button.image = img
