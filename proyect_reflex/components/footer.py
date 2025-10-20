import reflex as rx
import datetime
from proyect_reflex.styles.styles import colors as colors
from proyect_reflex.styles.fonts import Fonts as Fonts
from proyect_reflex.styles.styles import size as Size


def footer()-> rx.Component:
    return rx.vstack(
                rx.text(
                    "Contacto:",
                    font_family=Fonts.TITLE.value,
                    weight="bold",
                    size="6",
                    align="left",
                    as_="div",
                    color=colors.text_primary.value,
                    box_shadow= "#200139 5px 3px, #6A0DAD 9px 5px",
                    margin_bottom=Size.DEFAULT.value,
                ),
                rx.hstack(
                    #LINKELIND
                    rx.link(
                        rx.hstack(
                            rx.image(
                                src="icons/linkelind.svg",
                                width="2.5em",height="2.5em",
                                alt="Linkelind",
                            ),
                            rx.text(
                                "Linkelind",
                                font_family=Fonts.DEFAULT.value,
                                color=colors.text_primary.value,
                            ),
                            spacing="0",
                            align="center",
                        ),
                        href="https://www.linkedin.com/in/tec-ricardovillegas/",
                        is_external=True,
                    ),
                    #CORREO
                    rx.link(
                        rx.hstack(
                            rx.image(
                                src="icons/correo.svg",
                                width="2.5em",height="2.5em",
                                alt="Enviar correo, Sobre morado",
                            ),
                            rx.text(
                                "Correo",
                                font_family=Fonts.DEFAULT.value,
                                color=colors.text_primary.value,
                            ),
                            spacing="0",
                            align="center",
                        ),
                        href="mailto:villegasricardo310@gmail.com",
                        is_external=True,
                    ),
                    #CURRICULUM CV
                    rx.link(
                        rx.hstack(
                            rx.image(
                                src="icons/cv.svg",
                                width="2.5em",height="2.5em",
                                alt="Descargar CV, hoja con dobles en una esquina"
                            ),
                            rx.text(
                                "Descargar CV",
                                font_family=Fonts.DEFAULT.value,
                                color=colors.text_primary.value,
                            ),
                            spacing="0",
                            align="center",
                        ),
                        href="/RicardoVillegasCV.pdf",
                        is_external=True,
                    ),
                ),
                rx.vstack(
                    rx.avatar(
                        src="/logo.png",
                        width="5.5em",
                        height="3.5em",
                        margin_top="1em",
                        alt="Logotipo de Fixitall, Samurai con delineado que recuerda a un circuito electrónico",
                    ),
                    rx.text(
                        "FIXITALL",
                        font_family=Fonts.TITLE.value,
                        font_weight="900",
                        color=colors.text_secundary.value,
                    ),
                    spacing="0",
                    align_items="center",
                ),
                rx.link(
                        f"© 2025-{datetime.date.today().year} by Ricardo Villegas",
                        href="https://foundproyectjr.com",
                        font_family=Fonts.DEFAULT.value,
                        color=colors.text_secundary.value,
                        is_external=True,
                ),
                rx.text(
                    "Software desarrollado solo en pyhton by Reflex",
                    font_family=Fonts.DEFAULT.value,
                    color=colors.text_secundary.value,
                ),
                align="center",
                spacing="0",
                margin_top="3em",
                margin_bottom="2em",
            ),   