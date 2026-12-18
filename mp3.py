print("test")
#idk why that works
#just Mia things I guess
import pygame
import tkinter as tk

window = tk.Tk()
window.geometry("300x200")


def play():
    pygame.ce.mixer.music.load()
    pygame.mixer.music.unload()


tk.Label(window, text="Top", bg="lightblue").pack(fill="x")
tk.Label(window, text="Middle", bg="lightgreen").pack(fill="both", expand=True)
tk.Label(window, text="Bottom", bg="lightpink").pack(fill="x")

window.mainloop()

