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
        self.create_dashboard()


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
            #sticky="nsew" (north south east west) means the sidebar will stretch to fill the entire cell in the grid, both vertically and horizontally.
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

    #CREATING DASHBOARD
    def create_dashboard(self):
        #Creating a frame for the dashboard section of the application.
        self.dashboard = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color="transparent"
        )
        #Placing the dashboard frame in the grid layout of the main window.
        self.dashboard.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=35,
            pady=30
        )

        #Dashboard heading
        self.heading = ctk.CTkLabel(
            self.dashboard,
            text="Dashboard",
            font=("Segoe UI", 30, "bold")
        )
        self.heading.pack(anchor="w")

        self.subtitle = ctk.CTkLabel(
            self.dashboard,
            text="Here's what's happening with your reminders.",
            font=("Segoe UI", 14),
            text_color="gray"
        )
        #w stands for west, meaning the label will be aligned to the left side of the dashboard frame.
        self.subtitle.pack(anchor="w", pady=(5, 25))

        #Overview section
        self.overview_label = ctk.CTkLabel(
            self.dashboard,
            text="Overview",
            font=("Segoe UI", 20, "bold")
        )
        self.overview_label.pack(anchor="w", pady=(5, 15))

        # Statistics cards
        #This will create the overview cards for the dashboard.
        #self.create_overview_cards()

        # Today's reminders
        self.today_label = ctk.CTkLabel(
            self.dashboard,
            text="Today's Reminders",
            font=("Segoe UI", 20, "bold")
        )
        self.today_label.pack(anchor="w", pady=(35, 15))

        self.empty_message = ctk.CTkLabel(
            self.dashboard,
            text="You're all caught up!\nYour reminders will appear here.",
            font=("Segoe UI", 15),
            text_color="gray"
        )
        self.empty_message.pack(pady=30)

        #This is where the add reminder button will be placed.
        # # Add reminder button
        # self.add_button = ctk.CTkButton(
        #     self.dashboard,
        #     text="+  Add Reminder",
        #     width=170,
        #     height=42,
        #     command=self.add_reminder
        # )

        #This will add the button to the dashboard frame.
        # self.add_button.pack(anchor="w", pady=15)



if __name__ == "__main__":
    #Creating an instance of the RemindMeApp class, which initializes the main application window.
    app = RemindMeApp()
    #Starting the main event loop of the application, which waits for user interactions.
    #Without this line, the window would appear and then immediately close.
    app.mainloop()