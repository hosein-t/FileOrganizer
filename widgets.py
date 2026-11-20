from customtkinter import CTkButton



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
