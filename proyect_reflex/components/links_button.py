import reflex as rx
from proyect_reflex.styles.fonts import Fonts as Fonts

def links_button(text:str, url:str, image:str)-> rx.Component:
    return rx.link(
                rx.button(
                    rx.hstack(
                        rx.image(
                            src=image,
                            width="1.5em",height="1.5em",
                        ),
                        rx.text(
                            text,
                            font_family=Fonts.BOTONES.value,
                        )
                    ),
                ),
                href=url,
                is_external=True,
                width="100%",
    )