import reflex as rx
from proyect_reflex.styles.styles import colors as colors
from proyect_reflex.styles.styles import Fonts as Fonts


class ToggleState(rx.State):
    mostrar: bool = False

    def alternar(self):
        self.mostrar = not self.mostrar

def button_toggle(image:str, text1:str, text2:str, url:str) -> rx.Component:
    return rx.box(
        rx.vstack(
        rx.button(
            rx.hstack(
                rx.image(
                    src=image,
                    width="1.5em",height="1.5em",
                ),
                rx.text(
                    text1,
                    font_family=Fonts.BOTONES.value,
                ),
            ),
            width="100%",
            on_click=ToggleState.alternar,   # 👈 cambia el estado
        ),
        rx.cond(
            ToggleState.mostrar,              # 👈 muestra solo si es True
            rx.box(
                rx.vstack(
                        rx.text(
                            text2,
                            font_family=Fonts.DEFAULT.value,
                            color=colors.text_primary.value,
                        ),
                        rx.video(
                            url=url,
                            width="auto",
                            height="auto",
                        ),
                    ),
            ),
        ),
        align="start"
    ),
    )