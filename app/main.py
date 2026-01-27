import sys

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
            sought_command= command[5:]
            if(sought_command in builtins):
                print(f"{sought_command} is a shell builtin")
            else:
                print(f"{sought_command}: command not found")
        else:
            print(f"{command}: command not found")



if __name__ == "__main__":
    main()
