import os

def create(path, debugger):
    print('Creating shortcut...')
    abs_path = os.path.abspath(path)
    print(abs_path, path)
    with open(abs_path+'.cmd', 'x') as output:
        output.write('cls\n')
        output.write(os.path.dirname(__file__)[:os.path.dirname(__file__)[::-1].find('\\')*-1]+'brainfuck.py '+os.path.abspath(path))
        if debugger:
            output.write(' -d')

    print('Shortcut successfully created')