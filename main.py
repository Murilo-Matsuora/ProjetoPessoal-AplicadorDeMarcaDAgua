import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import ImageTk, Image
import cv2
import numpy as np

original_image = None
display_image = None

def upload_image():
    global original_image, display_image
    
    file_types = [("Image files", "*.png;*.jpg;*.jpeg")]
    path = filedialog.askopenfilename(filetypes=file_types)
    
    if path:
        img_cv2 = cv2.imread(path)
        
        if img_cv2 is None:
            messagebox.showerror("Error", "Could not open image.")
            return

        img_rgb = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2RGB)
        
        original_image = Image.fromarray(img_rgb)
        
        max_size = (500, 500) 
        preview_img = original_image.copy()
        preview_img.thumbnail(max_size, Image.Resampling.LANCZOS)
        
        display_image = ImageTk.PhotoImage(preview_img)
        
        img_label.config(image=display_image, width=0, height=0, text="")

        save_button.grid(row=1, column=1, padx=10, pady=10)

        watermark_btn.grid(row=4, column=1, padx=10, pady=10)
        
        app.geometry("1280x720")
    else:
        print("No file chosen.")

def save_image():
    if original_image is None:
        return
    
    filepath = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG file", "*.png"), ("JPEG file", "*.jpg"), ("All files", "*.*")]
    )
    
    if filepath:
        original_image.save(filepath)
        messagebox.showinfo("Success", f"Image saved to:\n{filepath}")

def apply_watermark():
    global original_image, display_image

    
    watermark_cv2 = cv2.imread("watermark.png")
    if watermark_cv2 is None:
        messagebox.showerror("Error", "Could not open watermark.png")
        return

    img_array = np.array(original_image)
    watermark_rgb = cv2.cvtColor(watermark_cv2, cv2.COLOR_BGR2RGB)

    h, w, _ = img_array.shape
    watermark_resized = cv2.resize(watermark_rgb, (w, h))

    alpha = 0.7
    beta = 1.0 - alpha
    blended_array = cv2.addWeighted(img_array, alpha, watermark_resized, beta, 0)

    original_image = Image.fromarray(blended_array)

    preview_copy = original_image.copy()
    preview_copy.thumbnail((500, 500), Image.Resampling.LANCZOS)
    display_image = ImageTk.PhotoImage(preview_copy)
    
    img_label.config(image=display_image)
    messagebox.showinfo("Success", "Watermark applied!")

app = tk.Tk()
app.title("Watermarker")
app.geometry("1280x720")
app.config(bg="white")

app.option_add("*Button*Background", "lightgreen")
app.option_add("*Button*Padding", 5)

try:
    icon_img = ImageTk.PhotoImage(Image.open('watermark.png'))
    icon_label = tk.Label(app, image=icon_img, bg="white")
except:
    icon_label = tk.Label(app, text="[ Image Preview ]", bg="white", width=20, height=10)

icon_label.grid(row=0, column=0, padx=20, pady=20)

img_label = tk.Label(app, text="No Image Loaded", bg="lightgrey")
img_label.grid(row=0, column=1, padx=20, pady=20)

upload_button = tk.Button(app, text="Locate Image", command=upload_image)
upload_button.grid(row=1, column=0, padx=10, pady=10)

save_button = tk.Button(app, text="Save As...", command=save_image)
save_button.grid_forget() 

watermark_btn = tk.Button(app, text="Apply Watermark...", command=apply_watermark)
watermark_btn.grid_forget() 

app.mainloop()