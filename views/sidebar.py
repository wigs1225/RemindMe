import customtkinter as ctk
import styles

class Sidebar(ctk.CTkFrame):
    def __init__(self, master, navigate):
    
        super().__init__(
            master,
            corner_radius=0,
            width=220
        )
    
        #propagate false means the sidebar will maintain its s pecified width and height.
        self.grid_propagate(False)
    
        # Application title
        self.logo = ctk.CTkLabel(
            self,
            text="RemindMe",
            font=styles.HEADING_FONT
        )
        self.logo.pack(pady=(35, 45))
    
        # Navigation buttons
        self.nav_buttons = [
            "Dashboard",
            "All Reminders",
            "Completed",
            "Settings"
        ]
    
        #Loop through each button name and create a button for it in the sidebar.
        for item in self.nav_buttons:
    
            button = ctk.CTkButton(
                self,
                text=item,
                height=42,
                corner_radius=8,
                anchor="w",
                fg_color="transparent",
                hover_color=styles.HOVER,
                text_color=styles.TEXT,
                font=styles.BUTTON_FONT,
                #lambda function is used to pass the current button name (item) to the navigate method when the button is clicked.
                command=lambda name=item: navigate(name)
            )
    
            #Pack the button with padding.
            button.pack(
                fill="x",
                padx=15,
                pady=5
            )