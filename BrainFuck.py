"""
    main file, operating on given arguments and starting other files
"""
# definitions

def main(path: str, debugger: bool):
    """Main interpreter loader. [Used in two places]"""
    import interpreter.interpreter as compiler
    try:
        compiler.interpret(path, debugger)
    except Exception as caught_error:
        print('\n------------')
        print(type(caught_error).__name__, ': ', caught_error, sep='')
        # if debugger:
        # raise caught_error
try:
    from interpreter.cmd_arg import args, Argument, ArgumentError
    if 'debugger' not in args:
        args['debugger'] = None

    if 'help' in args:
        Argument.help()

    elif 'settings' in args and args['settings']:
        import interpreter.settings
    elif 'create_shortcut' in args and 'path' in args:
        import interpreter.create_shortcut as short
        try:
            short.create(args['path'], args['debugger'])
        except Exception as error:
            print()
            print('-------')
            print(type(error).__name__+':', error)
    elif 'create_shortcut' in args:
        raise ArgumentError('nie wskazano ścieżki dla skrótu')
    elif 'path' in args:
        main(args['path'], args['debugger'])
    else:
        print('Obowiązkowy argument --path nie został podany użyj -h/--help by wyświetlić pomoc')
        path = input('Podaj ścieżkę pliku, lub naciśnij enter by wyjść z programu\n')
        if path != '':
            main(path, False)
except ValueError as Error:
    print('-------')
    print(type(Error).__name__+':'+str(Error))
    print('By uzyskać więcej informacji na temat argumentów użyj --help/-h')

input("\nPress enter to exit :D\n")
