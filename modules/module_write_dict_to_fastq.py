import os
from typing import Dict, Tuple

def write_dict_to_fastq(seqs: Dict[str, Tuple[str, str]], filepath: str, force: bool = False) -> None:

    """
    Write dictionary to FASTQ file
    Args: seqs: dictionary
    filepath: where to put file
    """
    if not force and os.path.exists(filepath):
        raise FileExistsError(f"File {filepath} already exists. Use force=True to overwrite")
    output_dir = os.path.dirname(filepath)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)

    with open(filepath, 'w') as file:
        for name, (sequence, quality) in seqs.items():
            file.write(f"@{name}\n")
            file.write(f"{sequence}\n")
            file.write(f"+\n")
            file.write(f"{quality}\n")
