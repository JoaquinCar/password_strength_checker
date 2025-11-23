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
    # TODO: Tu código de conteo
    return {
        'length': len(password),
        'upper': 0,
        'lower': 0,
        'digits': 0,
        'special': 0
    }

def _calculate_score(counts, min_length, min_upper, min_lower, min_digits, min_special):
    """Función privada para calcular score"""
    # TODO: Tu lógica de scoring
    return 0

def _generate_feedback(password, counts, min_length, min_upper, min_lower, min_digits, min_special):
    """Función privada para generar recomendaciones"""
    # TODO: Tu lógica de feedback
    return []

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