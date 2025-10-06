def reverse_complement (*args):
        for arg in args[0:-1]:
            arg_complement = ''
            for i in range(len(arg)):
                if arg[i] == 'A': arg_complement = arg_complement + 'T'
                if arg[i] == 'T': arg_complement = arg_complement + 'A'
                if arg[i] == 'C': arg_complement = arg_complement + 'G'
                if arg[i] == 'G': arg_complement = arg_complement + 'C'
                if arg[i] == 'a': arg_complement = arg_complement + 't'
                if arg[i] == 't': arg_complement = arg_complement + 'a'
                if arg[i] == 'c': arg_complement = arg_complement + 'g'
                if arg[i] == 'g': arg_complement = arg_complement + 'c' 
            print(arg_complement[::-1])
