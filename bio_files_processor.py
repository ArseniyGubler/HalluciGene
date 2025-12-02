import os

#####################################################################################################################

def convert_multiline_fasta_to_oneline(input_fasta: str, output_fasta: str =  None) -> None:
    """
    Function takes input FASTA file and generate same fasta file but oneline
    Arguments:
    1) input_fasta: str
    2) output_fasta: str (input_fasta + "oneline")
    """
    if output_fasta is None:
        base, ext = os.path.splitext(input_fasta)
        output_fasta = f"{base}_oneline{ext}"
    sequences = {}
    current_seq_id = None
    current_seq_lines = []

    with open(input_fasta, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

# see new string — end previous
            if line.startswith('>'):
                if current_seq_id is not None:
                    sequences[current_seq_id] = ''.join(current_seq_lines)

# start new string
                current_seq_id = line
                current_seq_lines = []
# or continue:
            else:
                current_seq_lines.append(line)
# the last string is out of cycle
        if current_seq_id is not None:
            sequences[current_seq_id] = ''.join(current_seq_lines)

# write to output
    with open(output_fasta, 'w') as f:
        for seq_id, sequence in sequences.items():
            f.write(f"{seq_id}\n")
            f.write(f"{sequence}\n")

#####################################################################################################################

def parse_blast_output(input_file: str, output_file: str) -> None:
    """
    find best matches at BLAST
    Arguments
        1) input_file: txt input
        output_file: txt result
    """
    proteins = []
    with open(input_file, 'r') as f:
        lines = f.readlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if "Sequences producing significant alignments:" in line:
# skip first strings
            i += 4
            if i < len(lines):
# 65 is the length of first colomn
                protein_name = lines[i][:65].strip()
# delete ...
                if '...' in protein_name:
                    protein_name = protein_name.split('...')[0].strip()
                if protein_name:
                    proteins.append(protein_name)
        i += 1
    proteins.sort()
    with open(output_file, 'w') as f:
        for protein in proteins:
            f.write(f"{protein}\n")
