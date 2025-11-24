import argparse
import re
import string
import random
import checker
import generator
from utils import (
    Colors, print_colored, print_banner, print_separator,
    get_strength_color, get_strength_emoji, progress_bar
)

def print_check_results(result, password):
    """Imprime resultados del check de forma profesional"""
    
    print_separator('═', 60)
    print(f"{Colors.BOLD}{Colors.CYAN}  🔐 ANÁLISIS DE CONTRASEÑA{Colors.RESET}")
    print_separator('═', 60)
    
    # Mostrar password (censurada parcialmente)
    masked_password = password[:2] + '*' * (len(password) - 4) + password[-2:] if len(password) > 4 else '****'
    print(f"\n{Colors.BOLD}Password:{Colors.RESET} {masked_password} ({len(password)} caracteres)")
    
    # Fortaleza con color y emoji
    strength_color = get_strength_color(result['strength'])
    strength_emoji = get_strength_emoji(result['strength'])
    print(f"{Colors.BOLD}Fortaleza:{Colors.RESET} {strength_emoji} {strength_color}{result['strength']}{Colors.RESET}")
    
    # Barra de progreso
    print(f"{Colors.BOLD}Puntaje:{Colors.RESET}   {progress_bar(result['score'], result['max_score'])}")
    
    # Detalles
    print(f"\n{Colors.BOLD}{Colors.BLUE}📊 Composición:{Colors.RESET}")
    details = result['details']
    
    # Checkmarks para cada tipo
    check_upper = f"{Colors.GREEN}✓{Colors.RESET}" if details['upper'] > 0 else f"{Colors.RED}✗{Colors.RESET}"
    check_lower = f"{Colors.GREEN}✓{Colors.RESET}" if details['lower'] > 0 else f"{Colors.RED}✗{Colors.RESET}"
    check_digits = f"{Colors.GREEN}✓{Colors.RESET}" if details['digits'] > 0 else f"{Colors.RED}✗{Colors.RESET}"
    check_special = f"{Colors.GREEN}✓{Colors.RESET}" if details['special'] > 0 else f"{Colors.RED}✗{Colors.RESET}"
    
    print(f"  {check_upper} Mayúsculas: {details['upper']}")
    print(f"  {check_lower} Minúsculas: {details['lower']}")
    print(f"  {check_digits} Números:    {details['digits']}")
    print(f"  {check_special} Símbolos:   {details['special']}")
    
    # Feedback
    if result['feedback']:
        print(f"\n{Colors.BOLD}{Colors.YELLOW}💡 Recomendaciones:{Colors.RESET}")
        for tip in result['feedback']:
            print(f"  • {tip}")
    
    # Veredicto final
    print()
    print_separator('─', 60)
    if result['passed']:
        print(f"{Colors.GREEN}{Colors.BOLD}  ✅ PASSWORD APROBADA{Colors.RESET}")
    else:
        print(f"{Colors.RED}{Colors.BOLD}  ❌ PASSWORD RECHAZADA{Colors.RESET}")
    print_separator('─', 60)
    print()

def print_generate_results(password, show_strength=False):
    """Imprime la contraseña generada y opcionalmente su fortaleza"""
    print_separator('═', 60)
    print(f"{Colors.BOLD}{Colors.CYAN}  🔑 PASSWORD GENERADA{Colors.RESET}")
    print_separator('═', 60)
    
    print(f"\n{Colors.BOLD}Password:{Colors.RESET} {Colors.GREEN}{password}{Colors.RESET}")
    
    if show_strength:
        # Analizar la contraseña generada
        result = checker.check_password_strength(password)
        
        print(f"\n{Colors.BOLD}Fortaleza:{Colors.RESET} {get_strength_emoji(result['strength'])} {get_strength_color(result['strength'])}{result['strength']}{Colors.RESET}")
        print(f"{Colors.BOLD}Puntaje:{Colors.RESET}   {progress_bar(result['score'], result['max_score'])}")
        
    print_separator('─', 60)

def main():
    print_banner()
    
    # Parser principal
    parser = argparse.ArgumentParser(
        description='Password strength checker'
    )

    # Subparsers container
    subparsers = parser.add_subparsers(
        dest='command',
        help='Comandos disponibles'
    )
    
    # SUBCOMANDO: check
    parser_check = subparsers.add_parser(
        'check',
        help='Evaluar fortaleza de una contraseña'
    )
    
    # Argumentos para check
    parser_check.add_argument(
        'password', 
        help='Password to check'
    )
    parser_check.add_argument(
        '-l', '--min-length',
        type=int,
        default=16,
        help='Minimum password length (default: 16)'
    )
    parser_check.add_argument(
        '-U', '--min-upper',
        type=int, 
        default=2, 
        help='Minimum number of uppercase letters'
    )
    parser_check.add_argument(
        '-L', '--min-lower',  # Cambié a -L mayúscula
        type=int, 
        default=2, 
        help='Minimum number of lowercase letters'
    )
    parser_check.add_argument(
        '-d', '--min-digits',
        type=int, 
        default=2, 
        help='Minimum number of digits'
    )
    parser_check.add_argument(
        '-s', '--min-special',
        type=int, 
        default=2, 
        help='Minimum number of special characters'
    )
    
    # SUBCOMANDO: generate
    parser_generate = subparsers.add_parser(
        'generate',
        help='Generar una contraseña segura'
    )
    
    # Argumentos para generate
    parser_generate.add_argument(
        '-l', '--length',
        type=int,
        default=16,
        help='Longitud de la contraseña (default: 16)'
    )
    parser_generate.add_argument(
        '--no-symbols',
        action='store_true',
        help='Generar sin símbolos especiales'
    )
    parser_generate.add_argument(
        '--show-strength',
        action='store_true',
        help='Mostrar fortaleza de passwords generadas'
    )
    
    # PARSEAR
    args = parser.parse_args()
    
    # LÓGICA SEGÚN COMANDO
    if args.command == 'check':
        # Acceder a argumentos de CHECK
        password = args.password
        min_length = args.min_length
        min_upper = args.min_upper
        min_lower = args.min_lower
        min_digits = args.min_digits
        min_special = args.min_special
        
        # Llamar a check_password_strength()
        result = checker.check_password_strength(
            password, 
            min_length=min_length,
            min_upper=min_upper, 
            min_lower=min_lower, 
            min_digits=min_digits, 
            min_special=min_special
        )
        
        print_check_results(result, password)
        
    elif args.command == 'generate':
        # Acceder a argumentos de GENERATE
        length = args.length
        use_symbols = not args.no_symbols
        
        try:
            password = generator.generate_password(
                length=length,
                use_special=use_symbols,
                min_special=1 if use_symbols else 0
            )
            print_generate_results(password, show_strength=args.show_strength)
        except ValueError as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}")
        
    else:
        # Si no se especificó comando
        parser.print_help()

if __name__ == "__main__":
    main()