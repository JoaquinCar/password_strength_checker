import argparse
import re
import string
import random
import checker

def main():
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
    
    # PARSEAR
    args = parser.parse_args()
    
    # LÓGICA SEGÚN COMANDO
    if args.command == 'check':
        # Acceder a argumentos de CHECK
        password = args.password
        min_upper = args.min_upper
        min_lower = args.min_lower
        min_digits = args.min_digits
        min_special = args.min_special
        
        print(f'Password: {password}')
        print(f'Minimum uppercase: {min_upper}')
        print(f'Minimum lowercase: {min_lower}')
        print(f'Minimum digits: {min_digits}')
        print(f'Minimum special: {min_special}')
        
        # TODO: Llamar a check_password_strength()
        
    elif args.command == 'generate':
        # Acceder a argumentos de GENERATE
        length = args.length
        use_symbols = not args.no_symbols
        
        print(f'Generating password...')
        print(f'Length: {length}')
        print(f'Use symbols: {use_symbols}')
        
        # TODO: Llamar a generate_password()
        
    else:
        # Si no se especificó comando
        parser.print_help()

if __name__ == "__main__":
    main()