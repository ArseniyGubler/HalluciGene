from modules.module_is_nucleic_acid           import is_nucleic_acid
from modules.module_transcribe                import transcribe
from modules.module_reverse                   import reverse
from modules.module_complement                import complement
from modules.module_reverse_complement        import reverse_complement
from modules.module_calculate_average_quality import calculate_average_quality
from modules.module_calculate_gc_content      import calculate_gc_content
from modules.module_read_fastq_to_dict        import read_fastq_to_dict
from modules.module_write_dict_to_fastq       import write_dict_to_fastq
from typing import Union
import os

def filter_fastq(input_fastq: str, 
                 output_fastq : str,
                 gc_bounds: Union[tuple[int, int], int, float] = (0, 100),
                 length_bounds: Union[tuple[int, int], int, float] = (0, 2**32),
                 quality_threshold: int = 0,
                 force: bool = False) -> None:
    """
    This function filters FASTQ files by gc content, length and quality.
    Arguments:
        1) input_fastq: str — adress of input fastq file
        2) output_fastq: str — adress of output fastq file
        3) gc_bounds: int, float or tuple — allowed gc content (0, 100)
        4) length_bounds: int, float or tuple — allowed size of sequenses (0, 2**32)
        5) quality_threshold: int — allowed average quality (0)
        6) force: bool — force write even if output_fastq not empty (False)
    """

    sequences = read_fastq_to_dict(input_fastq)

    # normalize bounds
    if isinstance(gc_bounds, (int, float)):
        gc_min, gc_max = 0, gc_bounds
    else:
        gc_min, gc_max = gc_bounds

    if isinstance(length_bounds, (int, float)):
        len_min, len_max = 0, length_bounds
    else: 
        len_min, len_max = length_bounds

    # main
    filtered_seqs = {}
    for seq_name, (sequence, quality) in sequences.items():
        # check length
        seq_len = len(sequence)
        length_check = (seq_len >= len_min) and (seq_len <= len_max)
        # gc content check
        gc_content = calculate_gc_content(sequence)
        gc_check = (gc_content >= gc_min) and (gc_content <= gc_max)
        # quality check
        average_quality = calculate_average_quality(quality)
        quality_check = average_quality >= quality_threshold

        if length_check and gc_check and quality_check:
            filtered_seqs[seq_name] = (sequence, quality)

    write_dict_to_fastq(filtered_seqs, output_fastq, force = force)

def run_dna_rna_tools(*args):
    """
    This function run_dna_rna_tools analyses and transformes DNA and RNA sequences.
    Arguments:
    some sequenses: one, two or more.
    The last argument is a method that gives a command to function what to do.
    Methods:
    is_nucleic_acid    - checks is the sequenses valid or not
    transcribe         - returns transcribed seqquenses
    reverse            - returns reversed sequences
    complement         - returns complementary sequenses
    reverse_complement - returns reversed complementary sequenses
    """
    if args[-1] == 'is_nucleic_acid':
        is_nucleic_acid(args[:-1])
    if args[-1] == 'transcribe':
        transcribe(args[:-1])
    if args[-1] == 'reverse':
        reverse(args[:-1])
    if args[-1] == 'complement':
        complement(args[:-1])
    if args[-1] == 'reverse_complement':
        reverse_complement(args[:-1])
