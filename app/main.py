import sys
import os
import pathlib

builtins = {"exit", "echo", "type"}

def main():
    while(True):
        sys.stdout.write("$ ")
        command = input()
        if(command == "exit"):
            return
        elif(command[0:4] == "echo"):
            print(command[5:])
        elif(command.startswith("type ")):
            sought_command = command[5:]
            if(sought_command in builtins):
                print(f"{sought_command} is a shell builtin")
            else:
                command_found = False
                for path in os.environ["PATH"].split(os.pathsep):
                    print(path)
                    p = pathlib.Path(path)
                    for entry in p.glob('*'):
                        entry_string = str(entry).split(os.path.sep).pop()
                        if(entry_string == sought_command):
                            if entry.is_file() and os.access(entry, os.X_OK):
                                print(f"{sought_command} is {entry}")
                                command_found = True
                if(command_found):
                    continue
                print(f"{sought_command}: not found")
        else:
            print(f"{command}: command not found")



if __name__ == "__main__":
    main()
