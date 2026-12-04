from customtkinter import CTkButton, CTkFrame, CTkLabel
from tkinter_videoplayer import VideoPlayer
from CTkMessagebox import CTkMessagebox

from FileOrganizer.path_utils import get_asset
from FileOrganizer.views.tutorial_view import create_tutorial_widgets
from FileOrganizer.file_organizer import file_organizer
from FileOrganizer.views.create_sample_files_view import create_sample_files_widgets
from FileOrganizer.create_sample_files import create_sample_files



def video_player(frame, address):
    player = VideoPlayer(
        frame,
        video_path=address,
        width=640,
        height=360,
        autoplay=False,
        loop=True,
        controls=False
    )
    return player


class CreateWidgets:
    def __init__(self, master):
        self.master = master
        self.slider = None

        self.setup_buttons()

    def setup_buttons(self):
        self.create_button("Organize Files", 170, 115, command=self.file_organizer)
        self.create_button("How It Works?", 330, 115, command=self.tutorial)
        self.create_button(
            text="Generate Sample Files for Testing",
            x=170,
            y=175,
            width=310,
            command=self.create_sample_files
        )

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

        if msg.get() == "I'm Ready — Let's Start!":
            return True
        return False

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

    def tutorial(self):
        video_frame = CTkFrame(self.master, width=640, height=360)
        video_frame.place(y=360)

        player = video_player(video_frame, get_asset("tutorial.mp4"))
        player.frame.place(x=0, y=0, relwidth=1, relheight=1)

        self.animate_in(video_frame, player)

        create_tutorial_widgets(self.animate_out, video_frame, player)

    def file_organizer(self):
        if self.create_messagebox():
            self.success_operation(file_organizer)

    def create_sample_files(self):
        video_frame = CTkFrame(self.master, width=640, height=360)
        video_frame.place(y=360)

        player = video_player(video_frame, get_asset("process.mp4"))
        player.frame.place(x=0, y=0, relwidth=1, relheight=1)

        self.animate_in(video_frame, player)

        def command():
            if self.create_messagebox():
                self.success_operation(create_sample_files, int(self.slider.get()))
                self.animate_out(video_frame, player)

        self.slider = create_sample_files_widgets(
            video_frame,
            command,
            lambda: self.animate_out(video_frame, player)
        )

    def success_operation(self, function, parameter=None):
        video_frame = CTkFrame(self.master, width=640, height=360)
        video_frame.place(y=360)

        player = video_player(video_frame, get_asset("success.mp4"))
        player.frame.place(x=0, y=0, relwidth=1, relheight=1)

        self.animate_in(video_frame, player)

        CTkLabel(
            video_frame,
            text="✓  The operation was completed successfully!",
            font=("Segoe UI", 15, "bold"),
            text_color="#D1FAE5",
            fg_color="#064E3B",
            bg_color="#001100",
            corner_radius=12,
            border_width=1,
            border_color="#34D399",
            width=420,
            height=50,
            anchor="center"
        ).place(x=110, y=100)

        CTkButton(
            video_frame,
            text="OK",
            font=("Segoe UI", 14, "bold"),
            text_color="#D1FAE5",
            fg_color="#064E3B",
            bg_color="#001100",
            hover_color="#065F46",
            corner_radius=12,
            border_width=1,
            border_color="#34D399",
            width=100,
            height=40,
            cursor="hand2",
            command=lambda: self.animate_out(video_frame, player)
        ).place(x=270, y=170)

        if parameter:
            function(parameter)
        else:
            function()
