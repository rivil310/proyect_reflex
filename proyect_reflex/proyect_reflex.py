"""Welcome to Reflex! This file outlines the steps to create a basic app."""
import reflex as rx
from proyect_reflex.components.navbar import navbar_searchbar
from proyect_reflex.components.footer import footer
from proyect_reflex.views.header import header
from proyect_reflex.views.links import links
from proyect_reflex.styles.colors import colors as colors
import proyect_reflex.styles.styles as style

def index()-> rx.Component:
        return rx.box(
                navbar_searchbar(),
                rx.center(
                        rx.vstack(
                                header(),
                                links(),        
                                footer(),
                                max_width=style.MAX_WIDTH,
                                align_items="center",
                        ),       
                        margin_top=style.size.BIG.value,
                        spacing="2",
                        padding_left="1em",
                        padding_right="1em",
                ),
                background_image="linear-gradient(rgba(0,0,0,0.5), rgba(0,0,0,0.5)), url('/back102.jpg')",
                background_size="cover",
                background_position="center",
                background_attachment="fixed",
                min_height="100vh",
                #bg=colors.background.value,
                width="100%",
                height= "100%",
                margin="0",
        )

# Crear app
app = rx.App(
        style=style.BASE_STYLE,
        stylesheets=[
                #"https://fonts.googleapis.com/css2?family=Gugi&family=Press+Start+2P&display=swap",
                #"https://fonts.googleapis.com/css2?family=Gugi&family=Orbitron:wght@400..900&family=Press+Start+2P&display=swap"
                #"https://fonts.googleapis.com/css2?family=Rajdhani:wght@300;400;500;600;700&display=swap",
                "https://fonts.googleapis.com/css2?family=Gugi&family=Orbitron:wght@400..900&family=Rajdhani:wght@300;400;500;600;700&display=swap",
        ]
        )
app.add_page(index, title="WEBCV")