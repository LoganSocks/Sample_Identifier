import tkinter as tk
from tkinter import filedialog, messagebox
import librosa
import numpy as np

class BeatAnalyzerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Beat Genre and BPM Analyzer")
        self.root.geometry("400x400")

        self.label = tk.Label(root, text="Chose an audio file to analyze:")
        self.label.pack(pady = 20)

        self.button_Select = tk.Button(root, text = "Select Audio File", command = self.load_and_analyze, bg = "dark red", fg = "White")
        self.button_Select.pack(pady = 10)

        self.result_text = tk.StringVar()
        self.result_text.set("Results will be displayed here.")
        self.result_label = tk.Label(root, textvariable=self.result_text, justify = tk.LEFT)
        self.result_label.pack(pady = 20)

    def load_and_analyze(self):
        file_path = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3 *.wav")])
        
        if file_path:
            try:
                self.result_text.set("Analyzing selected file...")
                self.root.update_idletasks()

                y, sr = librosa.load(file_path)
                tempo, _ = librosa.beat.beat_track(y = y, sr = sr)
                tempo_value = tempo.item() if isinstance(tempo, np.ndarray) else tempo
                mfccs = librosa.feature.mfcc(y = y, sr = sr, n_mfcc = 13)
                mfccs_mean = np.mean(mfccs.T, axis = 0)
                formatted_features = [round(float(x), 2) for x in mfccs_mean[:3]]
                text_for_user = (
                    f"File =  {file_path.split('/')[-1]}\n"
                    f"BPM = {float(tempo_value):.2f}\n"
                    f"Mfccs Mean = {formatted_features}\n"
                )

                self.result_text.set(text_for_user)

            except Exception as ex:
                messagebox.showerror("Error", f"An error occurred while analyzing the file: {ex}")




root = tk.Tk()
app = BeatAnalyzerGUI(root)
root.mainloop()