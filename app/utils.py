def validate_params(prompt, temperature, top_p):
    if not prompt or not isinstance(prompt, str):
        return False
    if not (0 <= temperature <= 1):
        return False
    if not (0 <= top_p <= 1):
        return False
    
    return True
