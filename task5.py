
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from pathlib import Path

FILE = Path(__file__).with_name("diary.txt")
entries = FILE.read_text(encoding="utf-8").splitlines() if FILE.exists() else []
visible = []
selected = None

def new_entry():
    global selected
    selected = None
    diary.delete("1.0", tk.END)
    history.selection_clear(0, tk.END)
    status.config(text="Writing a new entry")

def view(mode="all"):
    new_entry()
    history.delete(0, tk.END)
    visible.clear()
    key = search.get().strip().lower()

    for i, entry in enumerate(entries):
        if (mode == "all" or
            (mode == "keyword" and key in entry.lower()) or
            (mode == "date" and entry.startswith(key + " | "))):
            history.insert(tk.END, entry)
            visible.append(i)

def select_entry(event):
    global selected
    if history.curselection():
        selected = visible[history.curselection()[0]]
        day, text = entries[selected].split(" | ", 1)
        diary.delete("1.0", tk.END)
        diary.insert(tk.END, text)
        status.config(text="Selected entry: " + day)

def save_file():
    FILE.write_text("\n".join(entries), encoding="utf-8")
    view()

def save(edit=False):
    if edit and selected is None:
        return messagebox.showwarning("Warning", "Select an entry first!")

    text = diary.get("1.0", tk.END).strip().replace("\n", " ")
    if not text:
        return messagebox.showwarning("Warning", "Write something!")

    if edit:
        day = entries[selected].split(" | ", 1)[0]
        entries[selected] = f"{day} | {text}"
    else:
        entries.append(f"{date.today()} | {text}")

    save_file()
    messagebox.showinfo("Success", "Entry updated!" if edit else "Entry saved!")

def delete():
    if selected is None:
        return messagebox.showwarning("Warning", "Select an entry first!")
    if messagebox.askyesno("Confirm", "Delete this memory?"):
        entries.pop(selected)
        save_file()

def show_dates():
    dates = sorted(set(e.split(" | ", 1)[0] for e in entries))
    messagebox.showinfo("Saved Dates", "\n".join(dates) or "No entries")

# GUI
root = tk.Tk()
root.title("Dear Diary")
root.geometry("900x600")
root.configure(bg="#F5F2FA")

tk.Label(root, text="Dear Diary ♡", font=("Georgia", 30),
         bg="#F5F2FA", fg="#55436E").pack(pady=10)

tk.Label(root, text="Your thoughts. Your memories. Your space.",
         bg="#F5F2FA", fg="#88799B").pack()

left = tk.Frame(root, bg="#E7DFF2", padx=15, pady=15)
left.pack(side="left", fill="y", padx=15, pady=20)

tk.Label(left, text="My Memories", font=("Georgia", 18),
         bg="#E7DFF2", fg="#55436E").pack(pady=10)

search = ttk.Entry(left, width=28)
search.pack(pady=5)

tk.Label(left, text="Keyword or YYYY-MM-DD", bg="#E7DFF2").pack()

tools = tk.Frame(left, bg="#E7DFF2")
tools.pack(pady=5)

for name, action in [("Search", lambda: view("keyword")),
                     ("By Date", lambda: view("date")), ("All", view)]:
    ttk.Button(tools, text=name, command=action, width=8).pack(side="left")

history = tk.Listbox(left, width=30, bg="#FFFCF7",
                     fg="#55436E", exportselection=False)
history.pack(fill="both", expand=True, pady=10)
history.bind("<<ListboxSelect>>", select_entry)

ttk.Button(left, text="Saved Dates", command=show_dates).pack()

right = tk.Frame(root, bg="#F5F2FA")
right.pack(side="left", fill="both", expand=True, padx=15, pady=20)

status = tk.Label(right, text="", bg="#F5F2FA", fg="#55436E")
status.pack(anchor="w")

diary = tk.Text(right, font=("Georgia", 15), bg="#FFFCF7",
                fg="#55436E", wrap="word", padx=15, pady=15)
diary.pack(fill="both", expand=True, pady=10)

buttons = tk.Frame(right, bg="#F5F2FA")
buttons.pack()

for name, action in [("New Entry", new_entry), ("Save New", save),
                     ("Edit Entry", lambda: save(True)), ("Delete", delete)]:
    ttk.Button(buttons, text=name, command=action).pack(side="left", padx=3)

view()
root.mainloop()
   