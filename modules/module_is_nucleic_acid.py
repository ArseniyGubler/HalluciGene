def is_nucleic_acid (*args):
    if args[-1] == 'is_nucleic_acid':
        for arg in args[0:-1]:
            if set(arg) <= {'A', 'T', 'G', 'C', 'U', 'a', 't', 'g', 'c', 'u'}:
                print('Is a nucleic acid')
            else: print('Is not a nucleic acid')
