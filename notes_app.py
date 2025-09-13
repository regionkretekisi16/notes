import tkinter as tk
from tkinter import messagebox
import os

FILE_NAME = "notes.txt"

# baca catatan dari file

def read_notes():
    if not os.path.exists(FILE_NAME):
         return[]
    with open(FILE_NAME, "r", encoding="utf-8")as f:
          return f.readlines()
    

# simpan catatan di file

def save_notes(notes):
      with open(FILE_NAME, "w", encoding="utf-8") as f:
            for note in notes:
                  f.write(note.strip() + "\n")


# Tambah catatan baru

def add_note():
      note = entry.get().strip()
      if note:
            listbox.insert(tk.END, note)
            save_notes(listbox.get(0, tk.END))
            entry.delete(0,tk.END)
      else:
            messagebox.showwarning("Peringatan", "catatan tidak boleh kosong!")
        
 # Hapus Catatan
def delete_note():
      try:
          selected = listbox.curselection()[0]
          listbox.delete(selected)
          save_notes(listbox.get(0, tk.END))
      except IndentationError:
            messagebox.showwarning("Peringatan", "pilih catatan yang ingin dihapus!")

 # Load catatan saat aplikasi dibuka
def load_notes():
      notes = read_notes()
      for note in notes:
            listbox.insert(tk.END, note.strip())


# Gui

root = tk.Tk()
root.title("Aplikasi Catatan")
root.geometry("500x500")

frame = tk.Frame(root)
frame.pack(pady=10)

listbox = tk.Listbox(frame, width=40, height=10)
listbox.pack(side=tk.LEFT, padx=5)

scrollbar = tk.Scrollbar(frame, orient=tk.VERTICAL)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)

entry = tk.Entry(root, width=30)
entry.pack(pady=5)

btn_frame = tk.Frame(root)
btn_frame.pack()

btn_add = tk.Button(btn_frame,text="Tambah Catatan", command=add_note)
btn_add.grid(row=0, column=0, padx=5)

btn_delete = tk.Button(btn_frame, text="Hapus Catatan", command= delete_note)
btn_delete.grid(row=0, column=1, padx=5)

load_notes()

root.mainloop()
       
