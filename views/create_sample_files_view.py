from customtkinter import CTkLabel, CTkButton, CTkSlider



def create_sample_files_widgets(video_frame, command, animate_out):
    CTkLabel(
        video_frame,
        text="Enter the number of files to generate:",
        font=("Segoe UI", 15, "bold"),
        text_color="#DBEAFE",
        fg_color="#123A83",
        bg_color="#104c7e",
        corner_radius=12,
        border_width=1,
        border_color="#3979D6",
        width=300,
        height=50,
        anchor="center"
    ).place(x=170, y=80)

    value_label = CTkLabel(
        video_frame,
        text="500",
        font=("Segoe UI", 16, "bold"),
        text_color="#DBEAFE",
        fg_color="#123A83",
        bg_color="#115da0",
        corner_radius=10,
        border_width=1,
        border_color="#3979D6",
        width=70,
        height=40
    )
    value_label.place(x=285, y=150)

    def update_value(value):
        value_label.configure(text=str(int(value)))

    slider = CTkSlider(
        video_frame,
        from_=1,
        to=1000,
        number_of_steps=999,
        width=300,
        height=24,
        command=update_value,
        fg_color="#0B2452",
        bg_color="#0f5595",
        progress_color="#3979D6",
        button_color="#60A5FA",
        button_hover_color="#93C5FD",
        border_width=2,
        border_color="#3979D6"
    )
    slider.place(x=170, y=200)

    CTkButton(
        video_frame,
        text="Start",
        font=("Segoe UI", 14, "bold"),
        text_color="#DBEAFE",
        fg_color="#123A83",
        bg_color="#0e4c87",
        hover_color="#1C50A5",
        corner_radius=12,
        border_width=1,
        border_color="#3979D6",
        width=100,
        height=40,
        cursor="hand2",
        command=command
    ).place(x=323, y=260)

    CTkButton(
        video_frame,
        text="Cancel",
        font=("Segoe UI", 14, "bold"),
        text_color="#DBEAFE",
        fg_color="#123A83",
        bg_color="#0c4d87",
        hover_color="#1C50A5",
        corner_radius=12,
        border_width=1,
        border_color="#3979D6",
        width=100,
        height=40,
        cursor="hand2",
        command=animate_out
    ).place(x=218, y=260)

    return slider
