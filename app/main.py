import sys
import os
import pathlib
import subprocess
import re

builtins = {"exit", "echo", "type", "pwd", "cd"}
special_chars = {'$'}
input_pat = r'(\'[^\']*\')|(\"[^\"]*\")|\s*(\s)|(\S+\s?)\s*'
command_patt =  r'"[^"]*"|\'[^\']*\'|\S+'
#command_patt =  r'\'[^\']*\'|[\S^\']+'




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
    command_and_args = [g1 or g2 or g3 or g4 for g1, g2, g3, g4  in re.findall(input_pat, input)]
    real_string = ""
    for s in command_and_args:
        if(s[0] == '\'' and s[-1] == '\''):
            # Add s and move on
            real_string += s
            continue
        if(s[0] == '\"' and s[-1] == '\"'):
            # TODO some special chars are interpreted compared to singlequotes
            real_string += s
            continue
        s = s.replace("''", "")
        s = s.replace('""', '')
        for c in s:
            if c in (special_chars):
                # TODO Handle special char
                real_string += c
            else:
                real_string += c

    return real_string

def general_command(input):
    command_and_args = re.findall(command_patt, input)
    if (command_and_args == []):
        command = input
    else:
        command = command_and_args[0]
    # print(user_input)
    # print(command_and_args)
    (exists, path) = find_executable(command)
    if(exists):
        # Could also do this earlier with a capture pattern
        args = [s.replace("'","") for s in command_and_args[1:]]
        args = [s.replace('"','') for s in args]
        print(args)
        run_args =  [command] + args
        subprocess.run(run_args, executable=str(path))
    else: print(f"{command}: command not found")

def main():
    while(True):
        sys.stdout.write("$ ")
        inp = input()
        user_input = parse_input(inp)
        if(user_input.startswith("exit")):
            return
        elif(user_input[0:4] == "echo"):
            # Design choise, will also "incorrectly" remove unpaired quotes
            echo_user_input = user_input.replace("'", "")
            echo_user_input = echo_user_input.replace('"', '')
            print(echo_user_input[5:])
        elif(user_input.startswith("type ")):
            sought_command = user_input[5:]
            if(sought_command in builtins):
                print(f"{sought_command} is a shell builtin")
            else:
                (exists, path) = find_executable(sought_command)
                if(exists):
                    print(f"{sought_command} is {path}")
                else: print(f"{sought_command}: not found")
        elif(user_input.startswith("pwd")):
             print(os.getcwd())
        elif(user_input.startswith("cd")):
            sought_dir = user_input[3:]
            if(sought_dir == "~"):
                p = pathlib.Path(os.environ["HOME"])
                os.chdir(p)
            else:
                p = pathlib.Path(sought_dir)
                if(p.is_dir()):
                    os.chdir(p)
                else:
                    print(f"cd: {sought_dir}: No such file or directory")
        else:
            general_command(user_input)




if __name__ == "__main__":
    main()



    