# utils.py
"""
Utilidades compartidas para la herramienta
"""

class Colors:
    """Códigos ANSI para colores en terminal"""
    # Colores básicos
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    
    # Estilos
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'
    
    # Backgrounds
    BG_RED = '\033[101m'
    BG_GREEN = '\033[102m'
    BG_YELLOW = '\033[103m'

def print_colored(text, color):
    """Imprime texto con color"""
    print(f"{color}{text}{Colors.RESET}")

def print_banner():
    """Banner de bienvenida"""
    banner = f"""
{Colors.CYAN}{Colors.BOLD}
╔════════════════════════════════════════════════╗
║     🔐 Password Strength Checker v1.0         ║
║     Security Tool by Kino                      ║
╚════════════════════════════════════════════════╝
{Colors.RESET}
    """
    print(banner)

def print_separator(char='─', length=50):
    """Imprime una línea separadora"""
    print(f"{Colors.BLUE}{char * length}{Colors.RESET}")

def get_strength_color(strength):
    """Retorna el color según la fortaleza"""
    colors = {
        'MUY DÉBIL': Colors.RED,
        'DÉBIL': Colors.RED,
        'MEDIA': Colors.YELLOW,
        'FUERTE': Colors.GREEN,
        'MUY FUERTE': Colors.GREEN + Colors.BOLD
    }
    return colors.get(strength, Colors.WHITE)

def get_strength_emoji(strength):
    """Retorna emoji según fortaleza"""
    emojis = {
        'MUY DÉBIL': '🔴',
        'DÉBIL': '🔴',
        'MEDIA': '🟡',
        'FUERTE': '🟢',
        'MUY FUERTE': '🟢'
    }
    return emojis.get(strength, '⚪')

def progress_bar(score, max_score, width=30):
    """
    Genera una barra de progreso visual
    
    Args:
        score: Puntaje actual
        max_score: Puntaje máximo
        width: Ancho de la barra
    
    Returns:
        String con la barra
    """
    filled = int((score / max_score) * width)
    empty = width - filled
    
    # Caracteres para la barra
    bar_filled = '█' * filled
    bar_empty = '░' * empty
    
    # Color según porcentaje
    percentage = (score / max_score) * 100
    if percentage < 40:
        color = Colors.RED
    elif percentage < 70:
        color = Colors.YELLOW
    else:
        color = Colors.GREEN
    
    return f"{color}[{bar_filled}{bar_empty}]{Colors.RESET} {score}/{max_score}"