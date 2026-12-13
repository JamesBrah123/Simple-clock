import tkinter as tk
from time import strftime

Steve = tk.Tk()
Steve.overrideredirect(True)
Steve.attributes("-topmost", True)
Steve.title("Clock")
 

label = tk.Label(Steve, font=("Helvetica", 50), bg="black", fg="white")
label.pack()
def tick():
    label.config(text=strftime("%I:%M:%S:%p"))
    label.after(1000, tick)

tick()
def close(event):
    Steve.destroy()

Steve.bind("<Double-Button-1>", close)
Steve.focus_force()
Steve.bind("<F6>", close)
Steve.attributes("topmost", True)
def toggle_see_through(event):
    if float(Steve.attributes("-alpha")) < 1:
        Steve.attributes("alpha", 1.0)
    else:
        Steve.attributes("-alpha", 0.8)
Steve.bind("<button-1>", toggle_see_through)
Steve.mainloop()

