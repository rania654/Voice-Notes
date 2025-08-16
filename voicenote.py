import tkinter as tk
from tkinter import scrolledtext, messagebox
import speech_recognition as sr

class VoiceNoteTaker(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🎤 Purple Voice Notes")
        self.configure(bg="#2E004F")
        self.recognizer = sr.Recognizer()

        # Header
        tk.Label(
            self, text="Purple Voice-Controlled Note Taker",
            fg="#F0E6FA", bg="#2E004F",
            font=("Helvetica", 18, "bold")
        ).pack(pady=(10, 5))

        # Notes area
        self.text_area = scrolledtext.ScrolledText(
            self, wrap=tk.WORD, width=60, height=20,
            font=("Consolas", 12),
            bg="#4B0078", fg="#E3D3FF",
            insertbackground="#F0E6FA"
        )
        self.text_area.pack(padx=10, pady=5)

        # Buttons
        btn_frame = tk.Frame(self, bg="#2E004F")
        btn_frame.pack(pady=(5, 15))

        tk.Button(
            btn_frame, text="Start Recording 🎙️",
            command=self.listen_and_insert,
            bg="#7B1FA2", fg="#F0E6FA",
            activebackground="#9C27B0",
            font=("Helvetica", 12, "bold"),
            padx=10, pady=5
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            btn_frame, text="Save Notes 💾",
            command=self.save_notes,
            bg="#7B1FA2", fg="#F0E6FA",
            activebackground="#9C27B0",
            font=("Helvetica", 12, "bold"),
            padx=10, pady=5
        ).grid(row=0, column=1, padx=5)

    def listen_and_insert(self):
        with sr.Microphone() as mic:
            try:
                self.recognizer.adjust_for_ambient_noise(mic)
                audio = self.recognizer.listen(mic, timeout=5)
                text = self.recognizer.recognize_google(audio)
                self.text_area.insert(tk.END, text + "\n")
            except sr.WaitTimeoutError:
                messagebox.showwarning("Timeout", "No speech detected, please try again.")
            except sr.UnknownValueError:
                messagebox.showerror("Error", "Could not understand audio.")
            except sr.RequestError:
                messagebox.showerror("Error", "Speech Recognition service failed.")

    def save_notes(self):
        content = self.text_area.get("1.0", tk.END).strip()
        if not content:
            messagebox.showinfo("Empty", "No notes to save!")
            return

        try:
            with open("voice_notes.txt", "a", encoding="utf-8") as f:
                f.write(content + "\n\n")
            messagebox.showinfo("Saved", "Notes saved to voice_notes.txt")
            self.text_area.delete("1.0", tk.END)
        except Exception as e:
            messagebox.showerror("Error", f"Could not save notes: {e}")

if __name__ == "__main__":
    app = VoiceNoteTaker()
    app.mainloop()