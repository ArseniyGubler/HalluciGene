def transcribe (*args):
	for arg in args[0:-1]:
            arg_transcribed = ''
            for i in range(len(arg)):
                if arg[i] == 'A': arg_transcribed = arg_transcribed + 'U'
                if arg[i] == 'T': arg_transcribed = arg_transcribed + 'A'
                if arg[i] == 'C': arg_transcribed = arg_transcribed + 'G'
                if arg[i] == 'G': arg_transcribed = arg_transcribed + 'C'
                if arg[i] == 'a': arg_transcribed = arg_transcribed + 'u'
                if arg[i] == 't': arg_transcribed = arg_transcribed + 'a'
                if arg[i] == 'c': arg_transcribed = arg_transcribed + 'g'
                if arg[i] == 'g': arg_transcribed = arg_transcribed + 'c'
            print(arg_transcribed)
