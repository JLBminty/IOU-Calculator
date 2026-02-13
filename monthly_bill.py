import fileinput as fin
import tkinter as tk
from tkinter import filedialog

#global list for the parser to use:
accepted_chars = ['0','1','2','3','4','5','6','7','8','9','.','(','/','*','-','+','-',' ']
#global list for program:
bill_list = []

#reset bill list function for repeated button clicks
def clear_bills():
    bill_list.clear()

#file parser function
def parse_file(file):
    for line in fin.input(file,encoding="utf-8"):
        #print(line)
        new_line=''
        #find the first alpha-char and truncate the line at that index
        for char in line:
            if char not in accepted_chars:
                new_line = line[:line.find(char)]
                break
        #add new line to a list
        #print(new_line)
        bill_list.append(new_line)

#input function
    #takes a .txt file for the parser to read
    #should check for non-existent, incorrect type errors
def import_file():
    file_path = filedialog.askopenfilename(title="Select a file", filetypes=[("Text files", "*.txt")])
    if file_path:
        #print("Selected file:", file_path)
        parse_file(file_path)

#math doing function
    #returns the results of the parsed line
def do_math(expr):
    return eval(expr)

#sum function
    #tallies the results of math function: takes a list of arithmetic expressions
def add_bills():
    sum_total = 0
    for item in bill_list:
        #print(item)
        sum_total += do_math(item)
    #print(sum_total)
    return sum_total

#all functionality of clicking the tkinter button "import_button"
def btn_click():
    clear_bills()
    import_file()
    total = add_bills()

    message = "The bills for this month are: ${:.2f}".format(total)
    tk.messagebox.showinfo('Bills this month:', message)

#user interface script
win = tk.Tk()
win.title("Monthly Bill Calculator")
win.geometry('500x120')
win.configure(bg='black')
    #Create message for instructions
instruct_message = tk.Message(win, text="Select a file for calculation.", width=400, font=('TkDefaultFont',14), bg='black', fg='lightblue')
#result_mess.configure()
instruct_message.pack(pady=10)
    #Create an "Import File" button, will also trigger the pop-up window with the results (tkMessageBox)
import_button = tk.Button(win, text="Import File", bg='black', fg="white", command=btn_click)
import_button.pack()

#execute gui
win.mainloop()