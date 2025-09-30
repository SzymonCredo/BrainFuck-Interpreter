from interpreter.files import settings


def interpret(path: str, debugger):
    if debugger is None:
        debugger = bool(int(settings['auto_dev_mode']['value']))
    file = open(path, 'r', encoding="UTF-8").read()

    # prepare workspace
    workspace = [0]  # main list with first element
    pointer = 0  # pointer on first (now the only one) element of workspace

    # backend variables
    loops: list = []  # stack storing the loops index (now empty)
    index: int = 0  # index in file
    inputs: list = []  # stack for user input (you can insert more than one letter in input, but it needs to be read by program letter by letter

    if debugger:  # jeśli funkcje debugowania włączone powstaje automatyczny komunikat prośby input'u
        inp_marker = 'i: '
    else:
        inp_marker = ''

    while len(file) > index:
        command = file[index]
        index += 1

        if command == ',':
            if len(inputs) == 0:
                inputs = input(inp_marker)
                if inputs == '':
                    inputs = ['\n']
                else:
                    inputs = list(inputs)+['\n']
            workspace[pointer] = ord(inputs[0])
            del inputs[0]
        elif command == '.':
            print(chr(workspace[pointer]), end='')
        elif command == '+':
            workspace[pointer] += 1
        elif command == '-':
            workspace[pointer] -= 1
        elif command == '<':
            if pointer != 0:
                pointer -= 1
            else:
                raise IndexError(
                    'Index out of range\n   ' + file[0:index].replace('\n', '\n   ') + ' !invalid index \n\n' + str(
                        workspace) + '\n')
        elif command == '>':
            pointer += 1
            if settings['workspace_limit']['value'] != -1 and pointer > settings['workspace_limit']['value']:
                raise Exception('Przekroczono obszar pracy programu\n'+file[:index]+' !próba wejścia na błędny index')
            if pointer == len(workspace):
                workspace.append(0)
        elif command == '[':
            if workspace[pointer] != 0:
                loops.append(index)
            else:
                count = 0
                while file[index] != ']' or count != 0:
                    if file[index] == '[':
                        count += 1
                    if file[index] == ']':
                        count -= 1
                    index += 1
                index += 1
        elif command == ']':
            if len(loops) != 0:
                if workspace[pointer] == 0:
                    del loops[-1]
                else:
                    index = loops[-1]
            else:
                raise IndexError('No loops open')
        elif command == settings['custom_functions']['comment']['char'] and settings['custom_functions']['comment']['enable']:
            if index != len(file):
                index += 1
            else:
                raise IndexError(f'Expected "{settings["custom_functions"]["comment"]["char"]}"')
            while file[index] != settings['custom_functions']['comment']['char'] and len(file) > index:
                index += 1
            index += 1
            continue
        # additional for debugging
        elif debugger:
            custom_func = settings['custom_functions']
            if command == custom_func['inspection']['char'] and custom_func['inspection']['enable']:
                print(workspace, pointer)
            elif command == custom_func['marker']['char'] and custom_func['marker']['enable']:
                print('#####')
            else:
                continue
        else:
            continue
    if len(loops) != 0:
        raise ValueError(f'''Jedna z pętli nie została zamknięta\n
    {file[0:loops[0]]} !niedomknięta pętla''')

    if len(inputs) != 0:
        raise ValueError('The input from user is too long')
    if debugger:
        print('\n------------')
        print(workspace)
        print('pointer:', pointer)
    else:
        print()
