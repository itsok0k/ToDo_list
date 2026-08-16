
import sys



# Commands:
# (s)how -shows all the tasks titles
# see -prints the tasks content ->format:(title)
# (a)dd -adds a new task ->format:(title,content)
# complete/d(elete) -deletes a task ->format:(title)
# (e)xit -exits from the program(in terminal) and stops it



def load_file(separator_char,file_name):
    to_do = {}
    from_line_content =[]
    with open(file_name, "r") as file:
        lines = [line for line in file if line.strip()]

    with open(file_name, "w") as file:
        file.writelines(lines)

    with open(file_name,"r") as file:
        for current_line in file:
                from_line_content=current_line.split(separator_char)
                to_do[from_line_content[0]]=from_line_content[1]
    return to_do



def detect_command(to_do,input_command,separator_char,file_name):
    split_parameter=[] #command,parameter(s)
    string_with_x=[]
    split_parameter_comma=[] #parameter(s)
    key=0

    match input_command:
        case "s" | "show":
            for key in to_do:
                print(key)

        case "e" | "exit":
            sys.exit(0)

    if "("in input_command:
        split_parameter=input_command.split("(")
        string_with_x=split_parameter[1]

        split_parameter[1]=string_with_x.replace(")","")
        split_parameter_comma=split_parameter[1].split(",")

        match split_parameter[0]:
            case "see":
                print(to_do[split_parameter[1]])

            case "a" | "add":
                split_parameter_comma=split_parameter[1].split(",")
                with open(file_name, "a", encoding="utf-8") as f:
                    f.write(f"\n{split_parameter_comma[0]}-{split_parameter_comma[1]}")

            case "complete" | "d" | "delete":
                with open(file_name, 'r') as fr:
                    lines = fr.readlines()

                    with open(file_name, 'w') as fw:
                        for line in lines:
                            if line.find(split_parameter[1]) == -1:
                                fw.write(line)

    to_do = load_file(separator_char, file_name)
    return to_do



def print_instructions():
    print("  Commands:")
    print(" (s)how -shows all the tasks titles")
    print(" see -prints the tasks content ->format:(title)")
    print(" (a)dd -adds a new task ->format:(title,content)")
    print(" complete/d(elete) -deletes a task ->format:(title)")
    print(" (e)xit -exits from the program(in terminal) and stops it")



def check_input(input_text):
    split_parameter2=[] #command,parameter(s)
    split_parameter_comma2=[] #parameter(s)
    string_with_parenthesis=[]
    accepted_commands=["s","show","see","add","a","complete","delete","d","e","exit"]

    if "("in input_text:
        split_parameter2=input_text.split("(")
        string_with_parenthesis=split_parameter2[1]
        split_parameter2[1]=string_with_parenthesis.replace(")","")
        split_parameter_comma2=split_parameter2[1].split(",")

        if (split_parameter2[0]=="add" or split_parameter2[0]=="a") and len(split_parameter_comma2)!=2:
            print(f"Error:{split_parameter2[0]} takes exactly 2 arguments({len(split_parameter_comma2)} given)")
            sys.exit()

        if ((split_parameter2[0]=="show" or split_parameter2[0]=="s") or (split_parameter2[0]=="exit" or split_parameter2[0]=="e")) and len(split_parameter_comma2)!=0:
            print(f"Error:{split_parameter2[0]} takes exactly 0 arguments({len(split_parameter_comma2)} given)")
            sys.exit()

        if split_parameter2[0]=="see" and len(split_parameter_comma2)!=1:
            print(f"Error:{split_parameter2[0]} takes exactly 2 arguments({len(split_parameter_comma2)} given)")
            sys.exit()

        if (split_parameter2[0]=="complete" or split_parameter2[0]=="d" or split_parameter2[0]=="delete") and len(split_parameter_comma2)!=1:
            print(f"Error:{split_parameter2[0]} takes exactly 1 argument({len(split_parameter_comma2)} given)")
            sys.exit()

        if split_parameter2[0] not in accepted_commands:
            print("Error:invalid command name")
            sys.exit()

    if "(" not in input_text:
        if input_text not in accepted_commands:
            print("Error:invalid command name")
            sys.exit()


def main():
    print_instructions()

    separator_char="-"
    file_name="dictionary_list.txt"

    to_do=load_file(separator_char,file_name)

    while True:
        input_command=input()
        check_input(input_command)
        to_do=detect_command(to_do,input_command,separator_char,file_name)



if __name__ == '__main__':
    main()


