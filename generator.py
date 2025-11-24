

import random
import string

def generate_password(length=16, use_upper=True, use_lower=True, use_digits=True, use_special=True,
                     min_upper=1, min_lower=1, min_digits=1, min_special=1):
    
    # Preparar los conjuntos de caracteres
    chars_upper = string.ascii_uppercase if use_upper else ''
    chars_lower = string.ascii_lowercase if use_lower else ''
    chars_digits = string.digits if use_digits else ''
    chars_special = string.punctuation if use_special else ''
    
    # Combinar todos los chars disponibles
    all_chars = chars_upper + chars_lower + chars_digits + chars_special
    
    # Validación: debe haber al menos un tipo de caracter
    if not all_chars:
        raise ValueError("Debes habilitar al menos un tipo de caracter")
        
    password_chars = []
    
    # Asegurar mínimos de cada tipo
    if use_upper:
        for _ in range(min_upper):
            password_chars.append(random.choice(chars_upper))
            
    if use_lower:
        for _ in range(min_lower):
            password_chars.append(random.choice(chars_lower))
            
    if use_digits:
        for _ in range(min_digits):
            password_chars.append(random.choice(chars_digits))
            
    if use_special:
        for _ in range(min_special):
            password_chars.append(random.choice(chars_special))
            
    # Calcular cuántos caracteres faltan
    remaining = length - len(password_chars)
    
    # Validar que remaining >= 0
    if remaining < 0:
        raise ValueError(f"Longitud {length} es muy corta para cumplir requisitos mínimos")
    
    # Rellenar con caracteres aleatorios del conjunto completo
    for _ in range(remaining):
        password_chars.append(random.choice(all_chars))
        
    # Mezclar aleatoriamente
    random.shuffle(password_chars)
    
    # Convertir lista a string
    password = ''.join(password_chars)
    
    return password