import re
import string

def check_password_strength(password, min_length=16, min_upper=2, min_lower=2, min_digits=2, min_special=2):
    """Evalúa la fortaleza de una contraseña"""
    
    # Contar caracteres
    counts = _count_characters(password)
    
    # Calcular score
    score = _calculate_score(counts, min_length, min_upper, min_lower, min_digits, min_special)
    
    # Generar feedback
    feedback = _generate_feedback(password, counts, min_length, min_upper, min_lower, min_digits, min_special)
    
    # Determinar fortaleza
    strength = _determine_strength(score)
    passed = score >= 6
    
    return {
        'score': score,
        'max_score': 10,
        'strength': strength,
        'passed': passed,
        'feedback': feedback,
        'details': counts
    }

def _count_characters(password):
    """Función privada (helper) para contar caracteres"""
    counts = {
        'length': len(password),
        'upper': 0,
        'lower': 0,
        'digits': 0,
        'special': 0
    }
    
    for char in password:
        if char.isupper():
            counts['upper'] += 1
        elif char.islower():
            counts['lower'] += 1
        elif char.isdigit():
            counts['digits'] += 1
        else:
            # Asumimos que todo lo que no es letra ni dígito es especial/símbolo
            counts['special'] += 1
            
    return counts

def _calculate_score(counts, min_length, min_upper, min_lower, min_digits, min_special):
    """Función privada para calcular score"""
    score = 0
    
    # 1. Longitud (max 4 puntos)
    if counts['length'] >= min_length:
        score += 2
        if counts['length'] >= min_length + 4:
            score += 2
    elif counts['length'] >= min_length // 2:
        score += 1
        
    # 2. Tipos de caracteres (max 6 puntos)
    # Uppercase
    if counts['upper'] >= min_upper:
        score += 1.5
    elif counts['upper'] > 0:
        score += 0.5
        
    # Lowercase
    if counts['lower'] >= min_lower:
        score += 1.5
    elif counts['lower'] > 0:
        score += 0.5
        
    # Digits
    if counts['digits'] >= min_digits:
        score += 1.5
    elif counts['digits'] > 0:
        score += 0.5
        
    # Special
    if counts['special'] >= min_special:
        score += 1.5
    elif counts['special'] > 0:
        score += 0.5
        
    # Cap score at 10
    return min(10, score)

def _generate_feedback(password, counts, min_length, min_upper, min_lower, min_digits, min_special):
    """Función privada para generar recomendaciones"""
    feedback = []
    
    if counts['length'] < min_length:
        feedback.append(f"La contraseña es muy corta. Debería tener al menos {min_length} caracteres.")
        
    if counts['upper'] < min_upper:
        feedback.append(f"Faltan mayúsculas. Se recomiendan al menos {min_upper}.")
        
    if counts['lower'] < min_lower:
        feedback.append(f"Faltan minúsculas. Se recomiendan al menos {min_lower}.")
        
    if counts['digits'] < min_digits:
        feedback.append(f"Faltan números. Se recomiendan al menos {min_digits}.")
        
    if counts['special'] < min_special:
        feedback.append(f"Faltan caracteres especiales. Se recomiendan al menos {min_special}.")
        
    if not feedback:
        feedback.append("¡Excelente contraseña! Cumple con todos los criterios de seguridad.")
        
    return feedback

def _determine_strength(score):
    """Función privada para determinar nivel de fortaleza"""
    if score <= 3:
        return "DÉBIL"
    elif score <= 6:
        return "MEDIA"
    elif score <= 8:
        return "FUERTE"
    else:
        return "MUY FUERTE"