import reflex as rx
from proyect_reflex.styles.colors import colors as colors
from proyect_reflex.styles.styles import size as size
from proyect_reflex.styles.fonts import Fonts as Fonts


def navbar_searchbar() -> rx.Component:
    return rx.box(
            rx.hstack(
                    rx.heading(
                        "CV",
                        rx.text.span(
                            ".Ricardo Villegas",
                            color=colors.text_secundary.value,
                            box_shadow= "#200139 5px 3px, #6A0DAD 9px 5px",
                        ),
                        font_family=Fonts.LOGO.value,
                        color=colors.primario.value,
                        size="3", 
                        weight="bold", 
                        padding="0.5em",
                    ),
            ),
            position="sticky",
            background=colors.backseccion.value,
            width="100%",
            height= "50%",
            z_index="999",
            top="0",
    )