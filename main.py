import customtkinter as ctk

from views.sidebar import Sidebar
from views.dashboard import Dashboard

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

        # Create application components
        self.sidebar = Sidebar(
            self,
            self.navigate
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.dashboard = Dashboard(
            self,
            self.add_reminder
        )

        self.dashboard.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=35,
            pady=30
        )

    # BUTTON FUNCTIONS
    def navigate(self, page):

        print(f"Navigating to: {page}")

    def add_reminder(self):

        print("Add Reminder button clicked!")



if __name__ == "__main__":
    #Creating an instance of the RemindMeApp class, which initializes the main application window.
    app = RemindMeApp()
    #Starting the main event loop of the application, which waits for user interactions.
    #Without this line, the window would appear and then immediately close.
    app.mainloop()