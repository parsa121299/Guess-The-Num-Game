import os
import random

print("""
                              *&^%^gfJ%&*%^%58
                              %*^TV&TY&*^)BG&*G
                                      ^*&(^*())
                                      (U)*&:Y&Y
                                      *(P&Y&*Y
                                      }(U(Y)))
                                      ^*&(^*())
                                    (U)*&:Y&Y
                                    *(P&Y&*Y
                                  }(U(Y)))

                                  ^&&^&(*
                                  *&&^&)
                                  UIUY&&

                welcome to my  guess the num game
                i am Parsa and i created a new folder on your desktop
                this terminal game just run in Windows 10
                if you guess wrong num,one file will delete from this folder
                the folder name is GUESS THe NUM.
                the folder has 22 files
                if all files deleted,my game will shut down your Windows
                tip: this game is avaliable for Windows 10
""")
n=os.getlogin()
folder = f"C://Users//{n}//Desktop//GUESS THE NUM"
os.makedirs(folder, exist_ok=True)
for i in range(1, 23):
    p = f"{folder}//{i}.txt"
    with open(p, "w") as f:
        f.write(str(i))
print("all files created successfuly".title())
answer=random.randint(1,100)
for i in range(1,23):
    a=int(input("what is the num?".title()))
    if a>answer:
        print("TOO HIGH")
        os.remove(f"{folder}//{i}.txt")
    elif a<answer:
        print("TOO LOW")
        os.remove(f"{folder}//{i}.txt")
    else:
        print("YOU WON")
        break
import tkinter as tk


root = tk.Tk()
root.title("Windows Error")
root.attributes("-fullscreen", True)
root.configure(bg="#0078D7")

label = tk.Label(
    root,
    text=":(",
    font=("Arial", 100),
    fg="white",
    bg="#0078D7"
)
label.pack(anchor="w", padx=100, pady=50)

label = tk.Label(
    root,
    text="Your PC ran into a problem and needs to restart.",
    font=("Arial", 25),
    fg="white",
    bg="#0078D7"
)
label.pack(anchor="w", padx=100)

label = tk.Label(
    root,
    text="GAME ERROR\n\nLIKO GUESS THE NUM\n\nThis is a simulated Windows error.",
    font=("Consolas", 16),
    fg="white",
    bg="#0078D7"
)
label.pack(anchor="w", padx=100, pady=40)

root.after(3000, root.destroy)

root.mainloop()
