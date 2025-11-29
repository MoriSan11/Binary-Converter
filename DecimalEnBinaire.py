from tkinter import *
from tkinter import messagebox



def convert():
    try:
        T=""
        a=int(input.get())
        Q=a//2
        mod1=a%2
        T+=str(mod1)
        while True:
            mod=Q%2
            Q=Q//2
            T+=str(mod)
            if Q==0:
                break
        input2.insert(0,T[::-1])
        cnv.config(state="disabled")
        
    except:
        messagebox.showerror('Erreur','Please Enter A Valid Input!',parent=window)
        # erreur()



def ressayer():
    cnv.config(state="active")
    input.delete(0,END)
    input2.delete(0,END)







window=Tk()
window.geometry('500x500')
window.title("Decimal To Binary Converter")
window.resizable(height=FALSE, width=FALSE)
# icon=PhotoImage(file="OIP.gif")
# window.iconphoto(True,icon)
photo=PhotoImage(file="C:\decimal to binary converter\Binary.png")
# photo=PhotoImage(file=resource_path("Binary.png"))

window.config(bg="#DDD8D8")
label_image=Label(window,image=photo)
label=Label(window,text="██▓▒­░⡷⠂𝚆𝙴𝙻𝙲𝙾𝙼𝙴 𝚃𝙾 𝙱𝙸𝙽𝙰𝚁𝚈 𝙲𝙾𝙽𝚅𝙴𝚁𝚃𝙴𝚁⠐⢾░▒▓██",font=("courier",15,"bold"),bg="#DDD8D8")
label_image.place(x=95,y=40)
label.pack()
decimal_nbr=Label(window,text=" 𝑬𝑵𝑻𝑬𝑹 𝑻𝑯𝑬 𝑫𝑬𝑪𝑰𝑴𝑨𝑳 𝑵𝑼𝑴𝑩𝑬𝑹:",bg="#DDD8D8")
decimal_nbr.place(x=0,y=250)
input=Entry()
input.place(x=0,y=270)
input.config(width=30,font=('OCR A Extended', 15),border="2",background='white')

cnv=Button(command=convert)
cnv.place(x=360,y=270)
cnv.config(text='𝑪𝑶𝑵𝑽𝑬𝑹𝑻',font=(15))

input2=Entry()
input2.place(x=0,y=370)
input2.config(width=30,font=('OCR A Extended', 15),border="2",background='white')




try_again=Button(command=ressayer)
try_again.place(x=200,y=420)
try_again.config(text='𝑻𝑹𝒀 𝑨𝑮𝑨𝑰𝑵',font=(15))


window.mainloop()























#Code Source

# T=""
# a=int(input("donner un nbr: "))
# Q=a//2
# mod1=a%2
# T+=str(mod1)
# while True:
#     mod=Q%2
#     Q=Q//2
#     T+=str(mod)
#     if Q==0:
#         break
# print("le nombre binaire est: ",T[::-1])
# print("Press [1] to try again")
# print("press [2] to exit")
# while True:
#     decision=input("")
#     if decision=="1":
#         T=""
#         a=int(input("donner un nbr: "))
#         Q=a//2
#         mod1=a%2
#         T+=str(mod1)
#         while True:
#             mod=Q%2
#             Q=Q//2
#             T+=str(mod)
#             if Q==0:
#                 break
#         print("le nombre binaire est: ",T[::-1])
#     else:
#         break








