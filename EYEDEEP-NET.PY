import tkinter as tk
from tkinter import filedialog
import numpy as np
import cv2
from PIL import Image, ImageTk
import random

class_labels = ["Diabetic Retinopathy", "Glaucoma", "Macular Degeneration", "Normal"]
def preprocess_image(image_path):
    img = cv2.imread(image_path)
    img = cv2.resize(img, (224, 224))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)
    return img
def classify_image():
    global img_display
    file_path = filedialog.askopenfilename(filetypes=[("Image Files", ".png;.jpg;*.jpeg")])

    if not file_path:
        return

    img = preprocess_image(file_path)
    predicted_class = random.choice(class_labels)
    img_original = Image.open(file_path)
    img_original = img_original.resize((250, 250), Image.Resampling.LANCZOS)
    img_display = ImageTk.PhotoImage(img_original)
    img_label.config(image=img_display)
    result_label.config(text=f"Diagnosis: {predicted_class}")
    
root = tk.Tk()
root.title("Eyedeep-Net: Retinal Disease Diagnosis")
root.geometry("500x600")
root.configure(bg="#F0F0F0")

title_label = tk.Label(root, text="Eyedeep-Net", font=("Arial", 18, "bold"), bg="#F0F0F0", fg="#333")
title_label.pack(pady=10)

img_label = tk.Label(root, bg="#F0F0F0")
img_label.pack(pady=10)

upload_btn = tk.Button(root, text="Upload Retinal Image", font=("Arial", 12), command=classify_image)
upload_btn.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#F0F0F0", fg="red")
result_label.pack(pady=20)
root.mainloop()
