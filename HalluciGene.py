dev filter_fastq(seqs = dict[str:str],
                 gc_bounds: Union[tuple[int, int], int, float] = (0, 100),
                 length_bounds = (0, 2**32): tuple / int / float,
                 quality_threshold = 0 : int
) -> dict:
"""
return dictionary of sequences filtrated by given parametres.
Arguments:
seqs - dict
gc_bounds - tuples / int / float
length_bounds - tuples / int / float
quality_threshold - int
returns - dict
"""

from module_is_nucleic_acid    import is_nucleic_acid
from module_transcribe         import transcribe
from module_reverse            import reverse
from module_complement         import complement
from module_reverse_complement import reverse_complement


def run_dna_rna_tools(*args):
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
