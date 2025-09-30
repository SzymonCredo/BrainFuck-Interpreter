if __name__ == '__main__':
    from files import settings, com, app_info
else:
    from interpreter.files import settings, com, app_info

print('Ustawienia:')
print('By wyświetlić listę komend użyj help')
class AfterActionError(Exception):
    pass  # błąd pozwalający przejść przez wszystkie akcje i powrót do while(1) po podjęciu akcji



def get_location(path: str) -> any:
    try:
        global settings
        temp_settings = settings
        for i in path.split('/'):
            temp_settings = temp_settings[i]
        return temp_settings
    except KeyError:
        raise AfterActionError('Nieznane ustawienie "' + i + '"')


def show(parent=''):
    setti = settings
    if parent != '':
        setti = get_location(parent)
        if type(setti) is not dict:
            raise AfterActionError('Można wyświetlać jedynie dane dotyczące folderów')
        print(parent, '-', setti['desc'])
    if type(setti) == dict:
        for i in setti:
            if i == 'desc':
                continue
            if type(setti[i]) == dict:
                print('+', i)
            else:
                print('-', i, '-', setti[i])


while 1:
    try:
        command = input('> ').split(' ')
    except KeyboardInterrupt:
        import time, random
        for letter in 'exit\n':
            time.sleep(random.randrange(3, 4, 1)/10)
            print(letter, end='')
        print('Bye')
        break

    if command[0] == '':  # if commend empty ignore
        continue

    if command[0] not in com:  # if unknown commend
        print('Unknown command', command[0])
        continue

    try:
        if len(command) == 1:  # single word commends
            if command[0] == 'exit':
                print('Bye')
                break

            elif command[0] == 'help':
                print('--- Lista Komend: ---')
                for i in com:
                    print('-', i)
                print("Użyj help <komenda> by dowiedzieć się więcej o poszczególnych poleceniach")

            elif command[0] == 'info':
                print('---     BrainF*ck Interpreter      ---')
                print('--|', ("Autor: " + app_info['author']).center(30), '|--')
                print('--|', ("Wersja: " + app_info['version']).center(30), '|--')
                print('---             ######             ---')

            elif command[0] == "show":
                print(
                    "|| + oznacza folder, by do niego przejść użyj komendy move, by zobaczyć więcej na temat poszczególnych ustawień użyj show <ustawienie> ||")
                show('')

        elif len(command) == 2:
            if command[0] == "help":  # this commend can have one or zero arguments
                if command[1] in com:
                    name = command[1]
                    desc = com[name][0]
                    args = com[name][1]
                    str_args = ''
                    for i in args:
                        str_args += i + ' '
                    print(f"{name} {str_args} - {desc}")
                    for argument in args:
                        print("   ", argument, '-', args[argument])
                    del name, args, desc, str_args
                else:
                    print('Nieznana komenda po help')

            elif command[0] == "show":
                show(command[1])

        elif len(command) == 3:
            if command[0] == "set":
                setting_name = command[1].split('/')[-1]
                setting_path = (abs(command[1][::-1].find('/')) * -1) - 1
                # print(setting_path, command[1][:setting_path])
                setting_dir = get_location(command[1][:setting_path])
                if type(setting_dir[setting_name]) == str and len(str(command[2])) != 1 and len(setting_dir[setting_name]) == 1:
                    raise AfterActionError("Błędny typ danych oczekiwano char otrzymano string")
                try:
                    # print(setting_dir)
                    if type(setting_dir[setting_name]) == str:
                        setting_dir[setting_name] = str(command[2])
                    else:
                        if command[2] == "True" or command[2] == 'true':
                            command[2] = True
                        elif command[2] == "False" or command[2] == 'false':
                            command[2] = False
                        setting_dir[setting_name] = type(setting_dir[setting_name])(int(command[2]))
                    # print(setting_dir)
                except ValueError:
                    raise AfterActionError("Błędny typ danych oczekiwano " + type(setting_dir[setting_name]))

                from interpreter.files import dir
                with open(dir + 'settings.json', encoding='UTF-8', mode='w') as file:
                    from json import dump
                    dump(settings, file)
                del setting_name, setting_path, setting_dir
                print("Zmieniono wartość ustawienia", command[1], "na:", command[2])
        else:
            print("Nie podano obowiązkowego argumentu lub podano za dużo argumentów")
    except AfterActionError as info:
        print(info)
