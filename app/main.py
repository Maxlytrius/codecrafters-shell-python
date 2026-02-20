import sys
import os
import pathlib
import subprocess
import re

builtins = {"exit", "echo", "type", "pwd", "cd"}
special_chars = {'$'}
# 
# 4: Note that "'hello''world'" should equate to "helloworld", ergo said string should be matched as one item
input_pat = r'(\'[^\']*\')|("[^"]*")|((?:\S)+\s?)\s*|\s*(\s)'
command_patt =  r'"[^"]*"|\'[^\']*\'|\S+'
echo_patt =  r'[^"\']+'



def find_executable(sought_command: str) -> tuple[bool,pathlib.Path]:
    command_found = False
    for path in os.environ["PATH"].split(os.pathsep):
        p = pathlib.Path(path)
        for entry in p.glob('*'):
            entry_string = str(entry).split(os.path.sep).pop()
            if(entry_string == sought_command):
                if entry.is_file() and os.access(entry, os.X_OK):
                    return (True, entry)
    return (False, None)

def parse_input(input: str):
    matches = re.findall(input_pat, input)
    command_and_args = [g1 or g2 or g3 or g4 for g1, g2, g3, g4  in matches]
    #command_and_args = re.findall(input_pat, input)
    #print(command_and_args)
    for i in range(len(command_and_args)):
        match command_and_args[i][0]:
            case "'":
                command_and_args[i] = command_and_args[i].replace("'", "")
            case '"':
                command_and_args[i] = command_and_args[i].replace('"', '')
            case _:
                command_and_args[i] = command_and_args[i].replace('"', '').replace("'", "")
                for c in command_and_args[i]:
                    if c in special_chars:
                        # help
                        pass
    return command_and_args

def general_command(command, args):
    (exists, path) = find_executable(command)
    if(exists):
        #print(args)
        f_args = [a for a in args if a != " "]
        run_args =  [command] + f_args
        subprocess.run(run_args, executable=str(path))
    else: print(f"{command}: command not found")

def echo(input):
    final_string = ""
    for s in input:
        match s[0]:
            case "'":
                final_string += s.replace("'", "")
            case '"':
                final_string += s.replace('"', '')
            case _:
                final_string += s.replace('"', '').replace("'", "")
    print(final_string)
    

def main():
    while(True):
        sys.stdout.write("$ ")
        inp = input()
        user_input = parse_input(inp)
        #print(user_input)
        command = user_input[0].strip()
        user_input[0] = user_input[0].strip()
        #print(user_input)
        match user_input:
            case ["exit"]:
                return
            case ["echo", *args]:
                print("".join(args))
            case ["type", sought_command]:
                if sought_command in builtins:
                    print(f"{sought_command} is a shell builtin")
                else:
                    exists, path = find_executable(sought_command)
                    if exists:
                        print(f"{sought_command} is {path}")
                    else:
                        print(f"{sought_command}: not found")

            case ["pwd"]:
                print(os.getcwd())

            case ["cd", "~"]:
                os.chdir(os.environ["HOME"])

            case ["cd", sought_dir]:
                p = pathlib.Path(sought_dir)
                if p.is_dir():
                    os.chdir(p)
                else:
                    print(f"cd: {sought_dir}: No such file or directory")
            case _:
                    general_command(command, user_input[1:])




if __name__ == "__main__":
    main()



    