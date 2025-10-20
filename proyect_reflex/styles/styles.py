import reflex as rx
from enum import Enum
from .colors import colors as colors
from .fonts import Fonts as Fonts

MAX_WIDTH="600px"

class size(Enum):
    SMALL="0.5em"
    DEFAULT="1em"
    BIG="2em"


BASE_STYLE={
    "background_color":colors.background.value, 
    rx.button:{
        "width": "100%",
        "height": "100%",
        "display": "block",
        "padding": size.SMALL.value,
        "color": colors.text_primary.value,
        "background_color":colors.primario.value,
        "border_radius" : size.DEFAULT.value,
        "variant":"ghost",
        "_hover":{
            "background_color":colors.secundario.value,
            "color": colors.text_primary.value,
            "cursor": "pointer",
        }
    },
    rx.link:{
        "text_decoration":"none",
        "_hover":{
            "color":colors.text_primary.value,
        }
    },
    rx.accordion.item:{
        "font_family":Fonts.BOTONES.value,
        "bg":colors.primario.value,
        "_hover":{
            "background_color":colors.secundario.value,
            "color": colors.text_primary.value,
        },
    },
    rx.accordion.root:{
        "_hover":{
            "background_color":colors.secundario.value,
        },
    },
}