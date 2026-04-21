import tkinter as tk
from tkinter import messagebox

def generate_timetable():
    subjects = subject_entry.get("1.0", tk.END).strip().split(",")
    priorities = priority_entry.get("1.0", tk.END).strip().split(",")
    total_time = time_entry.get()

    if not subjects or not priorities:
        messagebox.showwarning("Error", "Enter subjects and priorities!")
        return

    if not total_time.isdigit():
        messagebox.showwarning("Error", "Enter valid time!")
        return

    subjects = [s.strip() for s in subjects if s.strip() != ""]
    priorities = [p.strip().lower() for p in priorities if p.strip() != ""]

    if len(subjects) != len(priorities):
        messagebox.showwarning("Error", "Subjects and priorities must match!")
        return

    total_time = int(total_time)

    # Assign weights (AI logic)
    weight_map = {"high": 3, "medium": 2, "low": 1}
    weights = []

    for p in priorities:
        weights.append(weight_map.get(p, 1))

    total_weight = sum(weights)

    # Allocate time based on weight
    time_slots = []
    current_time = 9  # Start at 9 AM

    timetable = "📅 SMART AI TIMETABLE\n\n"

    for i in range(len(subjects)):
        subject_time = round((weights[i] / total_weight) * total_time)

        for h in range(subject_time):
            end_time = current_time + 1
            timetable += f"{current_time}:00 - {end_time}:00  →  {subjects[i]}\n"
            current_time = end_time

    timetable += "\n⭐ Tip: Take 5-10 min break after each session!"

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, timetable)


# GUI
root = tk.Tk()
root.title("AI Smart Timetable Generator")
root.geometry("750x650")
root.config(bg="#0f172a")

title = tk.Label(root, text="🧠 AI Smart Timetable Generator",
                 font=("Segoe UI", 20, "bold"),
                 bg="#0f172a", fg="#38bdf8")
title.pack(pady=10)

frame = tk.Frame(root, bg="#1e293b")
frame.pack(pady=10, padx=20)

tk.Label(frame, text="📚 Subjects (comma separated)",
         bg="#1e293b", fg="white").pack()
subject_entry = tk.Text(frame, height=3, width=70)
subject_entry.pack(pady=5)

tk.Label(frame, text="⚡ Priorities (High, Medium, Low)",
         bg="#1e293b", fg="white").pack()
priority_entry = tk.Text(frame, height=3, width=70)
priority_entry.pack(pady=5)

tk.Label(frame, text="⏰ Total Study Time (hours)",
         bg="#1e293b", fg="white").pack()
time_entry = tk.Entry(frame)
time_entry.pack(pady=5)

btn = tk.Button(frame, text="Generate Timetable",
                command=generate_timetable,
                bg="#22c55e", fg="white",
                font=("Segoe UI", 11, "bold"))
btn.pack(pady=10)

output_text = tk.Text(root, height=18, width=85,
                      bg="#020617", fg="#22c55e")
output_text.pack(pady=10)

root.mainloop()