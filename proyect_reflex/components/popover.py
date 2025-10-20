import reflex as rx
from proyect_reflex.styles.styles import Fonts as Fonts
from proyect_reflex.styles.styles import colors as colors

def popover_button(image:str, text1:str, text2:str, url:str) -> rx.Component:
    return rx.popover.root(
                rx.popover.trigger(
                    rx.button(
                        rx.hstack(
                            rx.image(
                                src=image,
                                width="1.5em",height="1.5em",
                            ),
                            rx.text(
                                text1,
                                font_family=Fonts.BOTONES.value,
                                text_align="left",
                            ),
                        ),                        
                    ),
                ),
                rx.popover.content(
                    rx.vstack(
                        rx.text(
                            text2,
                            font_family=Fonts.DEFAULT.value,
                            text_align="justify",
                        ),
                        rx.video(
                            url=url,
                            width="auto",
                            height="auto",
                            alt="Video acerca del proyecto",
                        ),
                        align_items="center",
                        width="100%",
                    ),
                    background_color=colors.secundario.value,
                    color=colors.text_primary.value,
                    width="90vw",
                ),
    )