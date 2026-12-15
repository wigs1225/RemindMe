import customtkinter as ctk
import styles



# DEFAULT FRAME COMPONENT


def create_frame(parent, **kwargs):

    options = {
        "corner_radius": 12,
        "fg_color": styles.CARD
    }

    options.update(kwargs)

    return ctk.CTkFrame(parent, **options)



# DEFAULT LABEL COMPONENT

def create_label(parent, text, **kwargs):

    options = {
        "font": styles.BODY_FONT,
        "text_color": styles.TEXT
    }

    options.update(kwargs)

    return ctk.CTkLabel(
        parent,
        text=text,
        **options
    )


# DEFAULT BUTTON COMPONENT

def create_button(parent, text, command, **kwargs):

    options = {
        "font": styles.BUTTON_FONT,
        "fg_color": styles.ACCENT,
        "hover_color": styles.HOVER,
        "text_color": styles.TEXT,
        "corner_radius": 8
    }

    options.update(kwargs)

    return ctk.CTkButton(
        parent,
        text=text,
        command=command,
        **options
    )


# CARD COMPONENT

def create_card(parent, title, value, column):

    card = create_frame(
        parent,
        height=110
    )

    card.grid(
        row=0,
        column=column,
        padx=6,
        sticky="nsew"
    )

    card.grid_propagate(False)

    create_label(
        card,
        title,
        text_color=styles.SUBTEXT
    ).pack(
        anchor="w",
        padx=18,
        pady=(18, 5)
    )

    create_label(
        card,
        value,
        font=styles.HEADING_FONT
    ).pack(
        anchor="w",
        padx=18
    )

    return card
