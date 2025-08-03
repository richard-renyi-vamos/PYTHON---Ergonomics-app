import tkinter as tk
from tkinter import messagebox
import threading
import time
from playsound import playsound  # Optional sound reminder

# ---------- Settings ----------
STRETCH_INTERVAL = 60 * 60       # every 60 minutes
WATER_INTERVAL = 45 * 60         # every 45 minutes
POSTURE_INTERVAL = 30 * 60       # every 30 minutes
SOUND_PATH = "reminder.mp3"      # Optional: your reminder sound
# ------------------------------

running = True

def show_popup(title, message):
    messagebox.showinfo(title, message)

def play_sound():
    try:
        playsound(SOUND_PATH)
    except:
        pass  # Sound is optional

def reminder_loop(interval, title, message):
    while running:
        time.sleep(interval)
        if running:
            threading.Thread(target=show_popup, args=(title, message)).start()
            threading.Thread(target=play_sound).start()

def start_reminders():
    global running
    running = True
    threading.Thread(target=reminder_loop, args=(STRETCH_INTERVAL, "🧘‍♂️ Time to Stretch!", "Get up and stretch for 2-3 minutes!")).start()
    threading.Thread(target=reminder_loop, args=(WATER_INTERVAL, "💧 Hydration Break", "Drink a glass of water!")).start()
    threading.Thread(target=reminder_loop, args=(POSTURE_INTERVAL, "🪑 Posture Check", "Sit straight and relax your shoulders.")).start()

def stop_reminders():
    global running
    running = False

# GUI
app = tk.Tk()
app.title("Ergonomics Reminder App")
app.geometry("300x200")

tk.Label(app, text="Stay Healthy at Work! 💼", font=("Arial", 14)).pack(pady=10)

tk.Button(app, text="Start Reminders ✅", command=start_reminders, bg="lightgreen").pack(pady=5)
tk.Button(app, text="Stop Reminders ⛔", command=stop_reminders, bg="salmon").pack(pady=5)
tk.Button(app, text="Exit ❌", command=app.quit, bg="gray").pack(pady=20)

app.mainloop()
