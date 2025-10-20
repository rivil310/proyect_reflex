import reflex as rx
from proyect_reflex.components.links_button import links_button
from proyect_reflex.styles.styles import colors as colors
from proyect_reflex.styles.fonts import Fonts as Fonts
from proyect_reflex.styles.styles import size as size

def header()-> rx.Component:
    return rx.vstack(
                rx.hstack(
                    rx.avatar(src="/m2.jpg",border_radius="1em",border="4px solid #200139", width="6.5em",height="8.5em", margin_top="1em",alt="Fotografia de Ricardo Villegas"),
                    rx.vstack(
                        rx.text(
                        "Ricardo Villegas",
                        font_family=Fonts.TITLE.value,
                        font_weight="900",
                        color=colors.text_primary.value,
                        ),
                        rx.text(
                        "T.S.U en Electrónica | Freelance Python",
                        font_family=Fonts.DEFAULT.value,
                        font_weight="400",
                        color=colors.text_secundary.value,
                        ),
                        rx.hstack(
                            rx.text(
                                "24 años"
                            ),
                            rx.hstack(
                                rx.image(
                                    src="icons/location.svg",
                                    width="1.5em",height="1.5em",
                                ),
                                rx.text(
                                    "A Coruña, Spain",
                                ),
                                spacing="0",
                            ),
                            width="100%",
                            font_family=Fonts.DEFAULT.value,
                            font_size=size.DEFAULT.value,
                            color=colors.text_primary.value,
                        ),
                        rx.hstack(
                        #LINKELIND
                            rx.link(
                                rx.hstack(
                                    rx.image(
                                        src="icons/linkelind.svg",
                                        width="1.5em",height="1.5em",
                                        alt="Linkelind, logo de linkelind",
                                    ),
                                    rx.text(
                                     #   "Linkelind",
                                        font_family=Fonts.DEFAULT.value,
                                        color=colors.text_primary.value,
                                    ),
                                    spacing="0",
                                ),
                                href="https://www.linkedin.com/in/tec-ricardovillegas/",
                                is_external=True,
                            ),
                            #GITHUB
                            rx.link(
                                rx.hstack(
                                    rx.image(
                                        src="icons/github.svg",
                                        width="1.5em",height="1.5em",
                                        alt="GitHub, Logod de github",
                                    ),
                                    rx.text(
                                     #   "GitHub",
                                        font_family=Fonts.DEFAULT.value,
                                        color=colors.text_primary.value,
                                    ),
                                    spacing="0",
                                ),
                                href="https://github.com/rivil310?tab=projects",
                                is_external=True,
                            ),
                            #correo
                            rx.link(
                                rx.hstack(
                                    rx.image(
                                        src="icons/correo.svg",
                                        width="1.5em",height="1.5em",
                                        alt="Correo electrónico, Sobre de correo",
                                    ),
                                    rx.text(
                                      #  "Correo",
                                        font_family=Fonts.DEFAULT.value,
                                        color=colors.text_primary.value,
                                    ),
                                    spacing="0",
                                ),
                                href="mailto:villegasricardo310@gmail.com",
                                is_external=True,
                            ),
                            #CURRICULUM CV
                            rx.link(
                                rx.hstack(
                                    rx.image(
                                        src="icons/cv.svg",
                                        width="1.5em",height="1.5em",
                                        alt="Descargar CV, Hoja con dobles en esquina",
                                    ),
                                    rx.text(
                                     #   "Descargar CV",
                                        font_family=Fonts.DEFAULT.value,
                                        color=colors.text_primary.value,
                                    ),
                                    spacing="0",
                                ),
                                href="/RicardoVillegasCV.pdf",
                                is_external=True,
                            ),
                            spacing="6",
                        ),
                    spacing="0",
                    ),
                    width="100%",
                    align="center",
                    spacing="4"
                ),
                rx.text(
                    "Soy Técnico superior en Electrónica y desarrollador FullStack junior, ",
                    "tengo una gran pasion por la tecnologia, lo cual me llevó a desarrollarme en este mundo que consiste en la aplicación práctica de la ciencia, ",
                    "para de esta manera entender el como funciona todo lo nuevo que nos rodea y así a su vez, ",
                    "permitirme crear, diseñar y evaluar nuevas alternativas para dar solución a los problemas del dia a dia; así como tambien permitirme ser capaz de mantenerlas y reparalas para su debido uso. ",
                    "Más abajo podran encontrar mis proyectos mas relevantes, experiencias y mas información relevante.",
                    font_family=Fonts.DEFAULT.value,
                    text_align="justify",
                    color=colors.text_primary.value,

                ),
                rx.text(
                    "Si Quieres conocerme mejor:",
                    font_family=Fonts.TITLE.value,
                    color=colors.text_primary.value,
                    align="center",
                ),
                rx.video(
                    url="https://youtu.be/OuOrnvDeEQ8",
                    width="auto",
                    height="auto",
                    alt="Video acerca de mis intereses y objetivos",
                ),
                align_items= "center",
                spacing="3"
    )