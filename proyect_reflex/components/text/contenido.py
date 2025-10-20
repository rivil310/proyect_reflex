import reflex as rx
from proyect_reflex.styles.styles import Fonts as Fonts
from proyect_reflex.styles.styles import colors as colors


ozone=rx.text(
    "Tecnologías: Arduino IDE, Control de Potencia, Electrónica de Potencia, Sensores, Automatización. \n",
    "Diseño y desarrollo de un sistema portátil automatizado capaz de generar ozono para la esterilización segura de espacios clínicos.",
    "El dispositivo gestiona la potencia de una celda generadora de ozono mediante un microcontrolador Arduino, reduciendo el uso de agentes químicos nocivos como el cloro y acelerando la disponibilidad del área tratada.\n",
    "Impacto:\n " 
    "Reducción del tiempo de limpieza y eliminación eficaz de patógenos sin riesgos para la salud.",
    font_family=Fonts.DEFAULT.value,
    text_align="justify",
    white_space="pre-line",
    color=colors.text_primary.value,
)

frecuencia=rx.text(
    "Tecnologías: PIC18F4620, Sensor ADXL345, Lenguaje C,MAPLAB XC8, Diseño PCB (Proteus/ARES), LCD 16x2.\n",
    "Desarrollo de un sistema electrónico para medir y validar vibraciones en mesas de ensayo conforme a la norma COVENIN 717:1974.",
    "El sistema registra la aceleración en el eje Z y calcula la frecuencia de vibración efectiva (30–45 Hz), mostrando los resultados mediante procesamiento digital y visualización LCD.\n",
    "Impacto:\n",
    "Validación confiable de equipos industriales, permitiendo a la empresa verificar la conformidad de sus productos según normativa técnica.",
    font_family=Fonts.DEFAULT.value,
    text_align="justify",
    white_space="pre-line",
    color=colors.text_primary.value,
)

porton=rx.text(
    "Tecnologías: Electrónica Analógica, LDR, Bobinas, Reciclaje Electrónico, Seguridad.\n",
    "Diseño y construcción de un sensor de seguridad analógico para detectar obstáculos en portones eléctricos, deteniendo el movimiento ante la interrupción del haz luminoso.",
    "Desarrollado completamente con componentes reciclados y reutilizados, desde la recolección de piezas hasta el ensamblaje final.\n",
    "Impacto:\n ",
    "Aumento de la seguridad doméstica con un dispositivo sostenible, funcional y de bajo coste.\n",
    font_family=Fonts.DEFAULT.value,
    text_align="justify",
    white_space="pre-line",
    color=colors.text_primary.value,
)
