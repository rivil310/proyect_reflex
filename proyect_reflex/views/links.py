import reflex as rx
from proyect_reflex.components.text.contenido import ozone,frecuencia,porton
from proyect_reflex.components.links_button import links_button
from proyect_reflex.components.acordeon import arcobutton
from proyect_reflex.components.buttontoogle import button_toggle
from proyect_reflex.components.popover import popover_button
from proyect_reflex.styles.styles import size as size
from proyect_reflex.styles.styles import colors as colors
from proyect_reflex.styles.fonts import Fonts as Fonts

def links()-> rx.Component:
    return rx.vstack(
                #PROYECTOS
                rx.text(
                    "Proyectos: ",
                    font_family=Fonts.TITLE.value,
                    weight="bold",
                    size="6",
                    align="left",
                    as_="div",
                    color=colors.text_primary.value,
                    box_shadow= "#200139 5px 3px, #6A0DAD 9px 5px",
                ),
                #links_button("Generador ozono","https://www.twitch.tv/jabatz?lang=es","icons/ozone.svg"),
                #links_button("Frecuenciometro para mesa de pruebas","https://www.youtube.com/@Jabatz","icons/frecuency.svg"),
                #arcobutton("icons/ozone.svg","Generador ozono","proyecto tfg","https://www.youtube.com/watch?v=M_U-udJfyMQ"),
                #button_toggle("icons/ozone.svg","Generador ozono","proyecto tfg","https://www.youtube.com/watch?v=M_U-udJfyMQ"),
                popover_button("icons/ozone.svg",
                               "Generador ozono",
                               ozone,
                               "https://youtu.be/4b2XDVmscoI"
                ),
                popover_button("icons/frecuency.svg",
                               "Frecuenciometro para mesa de pruebas",
                               frecuencia,
                               "https://youtu.be/jJmga9o3kCI"
                ),
                popover_button("icons/sensordoor.svg", 
                               "Sensor de movimiento Analógico para porton eléctrico", 
                               porton, 
                               "https://youtu.be/bcavV176gLg"
                ),
                #EXPERIENCIA
                rx.text(
                    "Experiencias: ",
                    font_family=Fonts.TITLE.value,
                    weight="bold",
                    size="6",
                    align="left",
                    as_="div",
                    color=colors.text_primary.value,
                    box_shadow= "#200139 5px 3px, #6A0DAD 9px 5px",
                ),
                rx.accordion.root(
                    rx.accordion.item(
                        header=rx.text(
                        "Tecnico Electrónico - Semavenca",
                        text_align="left",
                        ),
                        content= rx.text(
                        "Participé activamente en proyectos de diseño, reparación y pruebas de sistemas electrónicos. Desarrollé ",
                        "un sistema de medición de vibración para mesas de pruebas con microcontroladores y sensores,",
                        "orientado a la validación bajo la norma COVENIN 717:1974. Además, realicé la reparación y optimización ",
                        "del sistema de control del horno de pruebas, clave para ensayos de temperatura en controladores y ",
                        "equipos LED. Colaboré en la fabricación y soldadura de un controlador con tecnología LoRa, pruebas de ",
                        "potencia, armado de circuitos, y la producción de prototipos y lámparas LED. Esta experiencia me ",
                        "permitió fortalecer mis habilidades en diseño electrónico, soldadura, programación de ",
                        "microcontroladores, validación de equipos y resolución de fallas en entornos de prueba reales.",
                        font_family=Fonts.DEFAULT.value,
                        text_align="justify",
                        ),
                    ),
                    rx.accordion.item(
                        header=rx.text(
                        "Técnico SAT - Fixitall (Marca Personal)",
                        text_align="left",
                        ),
                        content=rx.text(
                            "Reparación y mantenimiento de equipos electrónicos | Diagnóstico de fallas y sustitución de ",
                            "componentes | Soldadura y calibración | Pruebas de funcionamiento | Atención directa a clientes.\n" ,
                            "Logros: \n" ,
                            "-Realicé diagnóstico, reparación y mantenimiento de equipos electrónicos de consumo, mejorando la ",
                            "tasa de recuperación de dispositivos en un 85% de los casos atendidos.\n",
                            "-Gestioné la relación con clientes y la entrega final de equipos, fortaleciendo competencias en atención ",
                            "técnica personalizada.",
                            font_family=Fonts.DEFAULT.value,
                            text_align="justify",
                            white_space="pre-line",
                        ),
                    ),
                    rx.accordion.item(
                        header=rx.text(
                        "Profesor Particular",
                        text_align="left",
                        ),
                        content=rx.text(
                            "- Impartí clases particulares de matemáticas, cálculo y teoría de circuitos a " ,
                            "estudiantes de nivel bachillerato, universitario y técnico; logrando un 95% de ",
                            "aprobación en sus asignaturas.\n" ,
                            "- Elaboré materiales didácticos y ejercicios prácticos adaptados a cada nivel" ,
                            "de conocimiento.\n",
                            "- Refuerzo en resolución de problemas y aplicaciones prácticas en electrónica.\n" ,
                            "- Fortalecí mis competencias en comunicación técnica y transmisión de " ,
                            "conceptos complejos de manera clara y estructurada.",
                            font_family=Fonts.DEFAULT.value,
                            text_align="justify",
                            white_space="pre-line",
                        ),
                    ),
                    collapsible=True,
                    type="multiple",
                    width="100%",
                    color_scheme="purple",
                ),
            width="100%"
            )