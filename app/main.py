import sys
import os
import pathlib
import subprocess
import re

builtins = {"exit", "echo", "type", "pwd", "cd"}
special_chars = {'$'}
# Note that "'hello''world'" should equate to "helloworld", ergo said sting should be matches as one item
input_pat = r'([\'[^\']*\']+)|(\"[^\"]*\")|\s*(\s)|(\S+\s?)\s*'
command_patt =  r'"[^"]*"|\'[^\']*\'|\S+'
echo_patt =  r'[^"\']+'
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
        match user_input[0].strip():
            case "exit":
                return
            case "echo":
                # Design choice, will also "incorrectly" remove unpaired quotes
                #echo_user_input = user_input.replace("'", "")
                #echo_user_input = echo_user_input.replace('"', '')
                # print(user_input)
                # echo_user_input = re.findall(echo_patt, user_input)
                # print(echo_user_input)
                # echo_user_input = "".join(echo_user_input)
                # print(echo_user_input)
                # print(echo_user_input[5:])
                #echo(user_input[1:])
                print("".join(user_input[1:]))
        # TODO refactor
        # elif(user_input.startswith("type ")):
        #     sought_command = user_input[5:]
        #     if(sought_command in builtins):
        #         print(f"{sought_command} is a shell builtin")
        #     else:
        #         (exists, path) = find_executable(sought_command)
        #         if(exists):
        #             print(f"{sought_command} is {path}")
        #         else: print(f"{sought_command}: not found")
        # elif(user_input.startswith("pwd")):
        #      print(os.getcwd())
        # elif(user_input.startswith("cd")):
        #     sought_dir = user_input[3:]
        #     if(sought_dir == "~"):
        #         p = pathlib.Path(os.environ["HOME"])
        #         os.chdir(p)
        #     else:
        #         p = pathlib.Path(sought_dir)
        #         if(p.is_dir()):
        #             os.chdir(p)
        #         else:
        #             print(f"cd: {sought_dir}: No such file or directory")
            case _:
                    print("what")
                    #general_command(user_input)




if __name__ == "__main__":
    main()



    