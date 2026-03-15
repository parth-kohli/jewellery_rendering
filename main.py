import tkinter as tk
from PIL import Image, ImageTk
import glob
from engine.render_manager import render
from engine.paramaters import sample
import threading
stls = glob.glob("data/stl/*.stl")
stl = stls[0]
class RenderViewer:
    def __init__(self, root):
        self.root = root
        self.root.title("Jewelry Renderer")
        self.images = []
        self.params = []
        self.index = 0
        self.image_label = tk.Label(root)
        self.image_label.pack()
        self.loading_label = tk.Label(root, text="", font=("Arial", 14))
        self.loading_label.pack()
        self.param_text = tk.Text(root, height=8, width=40)
        self.param_text.pack()
        frame = tk.Frame(root)
        frame.pack()
        tk.Button(frame, text="Generate", command=self.generate).grid(row=0, column=0)
        tk.Button(frame, text="Next", command=self.next).grid(row=0, column=1)
        tk.Button(frame, text="Previous", command=self.prev).grid(row=0, column=2)
    def generate(self):
        self.loading_label.config(text="Rendering... please wait")
        thread = threading.Thread(target=self.generate_render)
        thread.start()
    def generate_render(self):
        params = sample()
        img_path = render(stl, params)

        self.images.append(img_path)
        self.params.append(params)
        self.index = len(self.images) - 1

        self.root.after(0, self.show)
    def show(self):
        self.loading_label.config(text="")
        img_path = self.images[self.index]
        img = Image.open(img_path)
        img = img.resize((500, 500))
        self.tk_img = ImageTk.PhotoImage(img)
        self.image_label.config(image=self.tk_img)
        self.param_text.delete("1.0", tk.END)
        self.param_text.insert(tk.END, str(self.params[self.index]))
    def next(self):
        if self.images:
            self.index = (self.index + 1) % len(self.images)
            self.show()**3
    def prev(self):
        if self.images:
            self.index = (self.index - 1) % len(self.images)
            self.show()
3
root = tk.Tk()
app = RenderViewer(root)
root.mainloop()