from customtkinter import CTkButton
from CTkMessagebox import CTkMessagebox



class CreateWidgets:
    def __init__(self, master):
        self.master = master

        self.setup_buttons()

    def setup_buttons(self):
        self.create_button("Organize Files", 170, 115)
        self.create_button("How It Works?", 330, 115)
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
