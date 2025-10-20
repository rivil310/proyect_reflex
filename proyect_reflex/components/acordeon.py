import reflex as rx
from proyect_reflex.styles.styles import Fonts as Fonts

def arcobutton(image:str, text1:str, text2:str, url:str)-> rx.Component:
    return rx.accordion.root(
            rx.accordion.item(
                rx.accordion.trigger(
                    rx.button(
                        rx.hstack(
                            rx.image(
                                src=image,
                                width="1.5em",height="1.5em",
                            ),
                            rx.text(
                                text1,
                                font_family=Fonts.BOTONES.value,
                                text_align="justify",
                            ),
                        ),
                        width="100%",
                        height="100%",
                    ),
                ),
                rx.accordion.content(
                    rx.vstack(
                        rx.text(
                            text2,
                            font_family=Fonts.DEFAULT.value,
                        ),
                        rx.video(
                            url=url,
                            width="auto",
                            height="auto",
                        ),
                    ),
                    padding="1em",
                ),        
            ),
            type="single",
            collapsible=True,
            color_scheme="purple",
            width="100%",
            border_radius="16px",
    ),