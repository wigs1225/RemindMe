import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

#Creating class for the main application window. ctk.CTk means this class inherits from Customtkinter's main window class.
class RemindMeApp(ctk.CTk):
    #constructor method for the class. This method is called when an instance of the class is created.
    def __init__(self):
        #Initializing the parent class (ctk.CTk) to ensure that the main window is set up correctly.
        super().__init__()

        #sets window title
        self.title("RemindMe")
        #sets window dimensions
        self.geometry("1100x700")
        #user may not resize the window to be smaller than 850x550
        self.minsize(850, 550)

        #Adding a label to the window
        # self.heading = ctk.CTkLabel(
        #     #self refers to the current instance of the class, which is the main application window.
        #     self,
        #     #text to be displayed in the label
        #     text="RemindMe",
        #     #font style and size for the label text
        #     font=("Segoe UI", 32, "bold")
        # )

        # #packs the label into the window with a vertical padding of 40.
        # self.heading.pack(pady=40)

        # Configure the main window layout
        #Allows the first column (dashboard) to expand and fill available space when the window is resized.
        self.grid_columnconfigure(1, weight=1)
        #Allows the entire row (both sidebar and dashboard) to expand and fill available space when the window is resized.
        self.grid_rowconfigure(0, weight=1)

        # Build application sections
        self.create_sidebar()
        #self.create_dashboard()


    #CREATING SIDEBAR
    def create_sidebar(self):

        #CTkFrame is a container used to create the sidebar.
        self.sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0
        )
        self.sidebar.grid(
            #row and column specify the position of the sidebar in the grid layout of the main window.
            row=0,
            column=0,
            #sticky="nsew" means the sidebar will stretch to fill the entire cell in the grid, both vertically and horizontally.
            sticky="nsew")

        #propagate false means the sidebar will maintain its s pecified width and height.
        self.sidebar.grid_propagate(False)

        # Application title
        self.logo = ctk.CTkLabel(
            self.sidebar,
            text="RemindMe",
            font=("Segoe UI", 26, "bold")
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
                self.sidebar,
                text=item,
                height=42,
                corner_radius=8,
                anchor="w",
                fg_color="transparent",
                hover_color="#343A46",
                #lambda function is used to pass the current button name (item) to the navigate method when the button is clicked.
                command=lambda name=item: self.navigate(name)
            )

            #Pack the button with padding.
            button.pack(
                fill="x",
                padx=15,
                pady=5
            )

if __name__ == "__main__":
    #Creating an instance of the RemindMeApp class, which initializes the main application window.
    app = RemindMeApp()
    #Starting the main event loop of the application, which waits for user interactions.
    #Without this line, the window would appear and then immediately close.
    app.mainloop()