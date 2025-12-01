from tkinter import *
import random

def checknumber():
    random_number = random.randint(1, 100)
    user_guess = int(Entry.get())

    Entry.delete(0, END)

    if user_guess < random_number:

        if user_guess + 10 > random_number:
            result = "You are very close! But still too low!"
            result_label.config(text=result, fg="Blue",bg="Light green",font=("Arial",20))
        
        elif user_guess + 20 > random_number:
            result = "You are close! But still too low!"
            result_label.config(text=result, fg="Blue",bg="Pink",font=("Arial",20))

        else:
            result = "Your guess is too low!"
            result_label.config(text=result, fg="Blue",bg="Red",font=("Arial",20)) 

    elif user_guess > random_number:
        
        if user_guess - 10 < random_number:
            result = "You are very close! But still too high!"
            result_label.config(text=result, fg="Blue",bg="Dark green",font=("Arial",20))
        
        elif user_guess - 20 < random_number:
            result = "You are close! But still too high!"
            result_label.config(text=result, fg="Blue",bg="Yellow",font=("Arial",20))

        else:
            result = "Your guess is too high!"
            result_label.config(text=result, fg="Blue",bg="Orange",font=("Arial",20))

    else:
        result = "Congratulations! You guessed it right!"
        result_label.config(text=result, fg="Blue",bg="Emerald Green",font=("Arial",20))



root = Tk()
root.title("Guess the number game")
root.geometry("680x550")
root.configure(bg="lightblue")



label1= Label(root,text="Guess the random number between 1 to 100",font=("Arial",25),bg="Cyan",fg="Red")
label1.place(x=15,y=30,height=50,width=650)

label = Label(root, text="Enter the random number",font=("Arial",25),bg="Cyan",fg="Dark Green")
label.place(x=150,y=100,height=40,width=400)
Entry = Entry(root,font=("Arial",15),bg="White",fg="Black")
Entry.place(x=150,y=150,height=40,width=400)

bt1 = Button(root, text="Check", font=("Arial", 20), bg="Green", fg="White",command= checknumber)
bt1.place(x=280, y=200, height=50, width=120)

result_label = Label(root, text="", font=("Arial", 20), bg="lightblue", fg="Black")
result_label.place(x=150, y=300, height=50, width=500)

root.mainloop()