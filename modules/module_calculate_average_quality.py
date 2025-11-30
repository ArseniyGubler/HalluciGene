def calculate_average_quality(quality_string: str) -> float: 
    if not quality_string:
        return 0.0
    total_quality = sum(ord(char) - 33 for char in quality_string)
    return total_quality / len(quality_string)
