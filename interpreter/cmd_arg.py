"""
    file for getting arguments from cmd
"""
from sys import argv

class ArgumentError(ValueError):
    """Special type of error for arguments"""
    def __init__(self, *msg):
        super().__init__(*msg)


class Argument:
    """Definition of argument"""
    list: list = []

    def __init__(self,
                 name: str,
                 type: type,
                 help: str = '',
                 obligatory: bool = True,
                 short: str = None  # short form of argument
                 ):
        self.name = name
        self.type = type
        self.help = help
        self.obligatory = obligatory
        if short is None and len(name) > 0:
            self.short = name[0]
        else:
            self.short = short

        Argument.list.append(self)

    def __repr__(self):
        return f"<Argument: {self.name}>"
    @staticmethod
    def help():
        print('Arguments for this application:')
        arg: Argument
        for arg in Argument.list:
            print(f'[{arg.name}/{arg.short}] <{str(arg.type.__name__)}> - {arg.help}')
        print('*the bool type of argument means that you shouldn\'t give any value to variable')



Argument('path', str, 'path of the interpreted file', True, '')
Argument('help', bool, 'show help for this interpreter')
Argument('settings', bool, 'go to the settings')
Argument('create_shortcut', bool, 'create shortcut for file .cmd')
Argument('debugger', bool, 'use debugger option for interpretation (work with shortcut)')

args = {}
def test_argument(arg_given: list):
    """ Sprawdza poprawność argumentów"""
    arg_name = arg_given[0]
    if arg_name[0] != '-':
        arg_name = 'path'
    parametr: Argument
    for parametr in Argument.list:
        if ('-'+parametr.short) == arg_name or \
                arg_name == ('--'+parametr.name) or \
                parametr.name == arg_name\
        :
            break
    else:
        raise ArgumentError('Unknown Argument: '+ arg_name)
    try:
        global args
        if len(arg_given) == 1 and parametr.type == bool:
            args[parametr.name] = True
        else:
            args[parametr.name] = parametr.type('='.join(arg_given[int(parametr.name != 'path'):]))
                # the part with int(paremetr.name [etc]) is because i need to skip the name of parametr but in path there is no name
    except TypeError:
        raise TypeError('Unexpected type in '+arg_name+' argument')
arg_list = [i.split('=') for i in argv[1:]]
set(map(test_argument, arg_list))

del arg_list, argv




