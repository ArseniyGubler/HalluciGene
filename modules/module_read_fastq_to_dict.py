import os
from pathlib import Path
from typing import Dict, Tuple

def read_fastq_to_dict(filepath: str) -> Dict[str, Tuple[str, str]]:
    """
    Take filepath of fastq file and retern dictionary  
    Args: filepath
    Returns: Dictionary
    """    
    sequences = {}
    with open(filepath, 'r') as file:
        while True:
            name = file.readline().strip()
            if not name:
                break
            seq = file.readline().strip()
            plus = file.readline().strip()
            quality = file.readline().strip()
            name = name[1:]
            sequences[name] = (seq, quality)
    
    return sequences
