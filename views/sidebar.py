import customtkinter as ctk
import styles
import components

class Sidebar(ctk.CTkFrame):
    def __init__(self, master, navigate):
    
        super().__init__(
            master,
            corner_radius=0,
            width=220,
            fg_color=styles.SIDEBAR
        )
    
        #propagate false means the sidebar will maintain its s pecified width and height.
        self.grid_propagate(False)
    
        # Application title
        components.create_label(
            self,
            "RemindMe",
            font=styles.HEADING_FONT
        ).pack(pady=(35, 45))
    
        # Navigation buttons
        self.nav_buttons = [
            "Dashboard",
            "All Reminders",
            "Completed",
            "Settings"
        ]
    
        #Loop through each button name and create a button for it in the sidebar.
        for item in self.nav_buttons:

            components.create_button(
                self,
                item,
                lambda name=item: navigate(name),
                height=42,
                anchor="w",
                fg_color="transparent"
            ).pack(
                fill="x",
                padx=15,
                pady=5
            )