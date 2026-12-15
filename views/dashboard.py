import customtkinter as ctk
import styles
import components

class Dashboard(ctk.CTkFrame):
    def __init__(self, master, add_reminder):
        super().__init__(
            master,
            corner_radius=0,
            fg_color="transparent"
        )
        

        # Dashboard heading
        components.create_label(
            self,
            "Dashboard",
            font=styles.HEADING_FONT
        ).pack(anchor="w")

        # Subtitle
        components.create_label(
            self,
            "Here's what's happening with your reminders.",
            text_color=styles.SUBTEXT
        ).pack(anchor="w", pady=(5, 25))

        # Overview section
        components.create_label(
            self,
            "Overview",
            font=styles.SUBHEADING_FONT
        ).pack(anchor="w", pady=(5, 15))

        #This creates the overview cards for the dashboard.
        self.create_overview_cards()

        # Today's reminders
        components.create_label(
            self,
            "Today's Reminders",
            font=styles.SUBHEADING_FONT
        ).pack(anchor="w", pady=(35, 15))

        # Placeholder for today's reminders
        components.create_label(
            self,
            "You're all caught up!\nYour reminders will appear here.",
            text_color=styles.SUBTEXT
        ).pack(pady=30)

        # Add reminder button
        components.create_button(
            self,
            "+  Add Reminder",
            add_reminder,
            width=170,
            height=42
        ).pack(anchor="w", pady=15)
    
    # OVERVIEW CARDS
    #Creates frames for the overview cards and populates them with data.
    def create_overview_cards(self):

        self.cards_frame = components.create_frame(
            self,
            fg_color="transparent"
        )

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

        for index, (title, value) in enumerate(card_data):

            components.create_card(
                self.cards_frame,
                title,
                value,
                index
            )