import customtkinter as ctk

class Dashboard(ctk.CTkFrame):
    def __init__(self, master, add_reminder):
        super().__init__(
            master,
            corner_radius=0,
            fg_color="transparent"
        )
        

        #Dashboard heading
        self.heading = ctk.CTkLabel(
            self,
            text="Dashboard",
            font=("Segoe UI", 30, "bold")
        )
        self.heading.pack(anchor="w")

        self.subtitle = ctk.CTkLabel(
            self,
            text="Here's what's happening with your reminders.",
            font=("Segoe UI", 14),
            text_color="gray"
        )
        #w stands for west, meaning the label will be aligned to the left side of the dashboard frame.
        self.subtitle.pack(anchor="w", pady=(5, 25))

        #Overview section
        self.overview_label = ctk.CTkLabel(
            self,
            text="Overview",
            font=("Segoe UI", 20, "bold")
        )
        self.overview_label.pack(anchor="w", pady=(5, 15))

        # Statistics cards
        #This creates the overview cards for the dashboard.
        self.create_overview_cards()

        # Today's reminders
        self.today_label = ctk.CTkLabel(
            self,
            text="Today's Reminders",
            font=("Segoe UI", 20, "bold")
        )
        self.today_label.pack(anchor="w", pady=(35, 15))

        self.empty_message = ctk.CTkLabel(
            self,
            text="You're all caught up!\nYour reminders will appear here.",
            font=("Segoe UI", 15),
            text_color="gray"
        )
        self.empty_message.pack(pady=30)

        #This is where the add reminder button is placed.
        # Add reminder button
        self.add_button = ctk.CTkButton(
            self,
            text="+  Add Reminder",
            width=170,
            height=42,
            command=add_reminder
        )

        #This will add the button to the dashboard frame.
        self.add_button.pack(anchor="w", pady=15)
    
    # OVERVIEW CARDS
    #Creates frames for the overview cards and populates them with data.
    def create_overview_cards(self):

        self.cards_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        #fill="x" means the frame will expand horizontally to fill the available space in the dashboard frame.
        self.cards_frame.pack(fill="x")

        self.cards_frame.grid_columnconfigure(
            (0, 1, 2),
            weight=1
        )

        card_data = [
            ("Due Today", "0"),
            ("Upcoming", "0"),
            ("Completed", "0")
        ]

        #title (name of the card) and value (number of reminders)
        #We use enumerate to get the index which we then use in the grid to place the cards in the correct column.
        for index, (title, value) in enumerate(card_data):

            #Create a new frame for each card.
            card = ctk.CTkFrame(
                self.cards_frame,
                corner_radius=12,
                height=110
            )

            #Place the card in the grid by position.
            card.grid(
                row=0,
                column=index,
                padx=6,
                sticky="nsew"
            )

            #False will stop the card from resizing to fit its contents.
            card.grid_propagate(False)

            #Title each card with the name of the card
            title_label = ctk.CTkLabel(
                card,
                text=title,
                font=("Segoe UI", 14),
                text_color="gray"
            )
            title_label.pack(
                anchor="w",
                padx=18,
                pady=(18, 5)
            )

            #Display the value for each card
            value_label = ctk.CTkLabel(
                card,
                text=value,
                font=("Segoe UI", 27, "bold")
            )
            value_label.pack(
                anchor="w",
                padx=18
            )