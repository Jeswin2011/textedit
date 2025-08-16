from tkinter import *
from tkinter.filedialog import askopenfilename,asksaveasfilename

window=Tk()
window.title("Editor")
window.geometry("600x500")

window.rowconfigure(0,minsize=800)
window.columnconfigure(1,minsize=800)

def openfile():
    filepath=askopenfilename(filetypes=[("Text File","*.txt"),("Python File","*.py"),("All Files","*.*")])
    if not filepath:
        return
    with open(filepath,"r") as inputfile:
        text=inputfile.read()
        texteditor.insert(END,text)
        inputfile.close()
    window.title(f"Editor-{filepath}")

def savefile():
    filepath=asksaveasfilename(defaultextension="txt",filetypes=[("Text File","*.txt"),("Python File","*.py"),("All Files","*.*")])
    if not filepath:
        return
    with open(filepath,"w") as outputfile:
        text=texteditor.get(1.0,END)
        outputfile.write(text)
    window.title(f"Editor-{filepath}")




texteditor=Text(window)
texteditor.grid(row=0,column=1,sticky="nsew")
framebtn=Frame(window,relief=RAISED,bd=3)
framebtn.grid(row=0,column=0,sticky="ns")
openbtn=Button(framebtn,text="Open File",command=openfile)
openbtn.grid(row=0,column=0,padx=5,pady=5,sticky="ew")
savebtn=Button(framebtn,text="Save File",command=savefile)
savebtn.grid(row=1,column=0,padx=5,pady=5,sticky="ew")


window.mainloop()