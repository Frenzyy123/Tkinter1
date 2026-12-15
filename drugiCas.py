
import tkinter as tk
from PIL import Image, ImageTk

window = tk.Tk()
window.title("Item list")
window.geometry("1024x720")

listbox = tk.Listbox(window,height = 50,font = ('Arial',20))
listbox.pack(side = "left", padx = 10, pady = 10)

product_list = ['Apple','Banana','Cherry','Watermelon','Mango']

product_descriptions = {
    "Apple": "Crisp, mildly sweet-tart pome fruit with edible skin and firm flesh, suited for snacking, baking, or cider.",
    "Banana": "Soft, naturally sweet elongated tropical berry with a peelable yellow skin, commonly eaten raw, blended, or baked.",
    "Cherry": "Small, round stone fruit with smooth skin and a central pit, ranging from sweet dark varieties to bright tart cultivars.",
    "Watermelon": "Large, heavy melon with a thick green rind and juicy, high-water-content sweet flesh dotted with seeds or seedless.",
    "Mango": "Juicy tropical drupe with a large flat seed and aromatic, sweet-tangy golden-orange flesh."
}

fruit_images = {
    'Apple' : 'jabuka.jpeg',
    'Banana' : 'Banana_on_black_background.jpg'
}

for product in product_list:
    listbox.insert(tk.END,product)

def select_product(event):
    selection = listbox.curselection()
    name = listbox.get(selection)
    description = product_descriptions[name]
    product_info.configure(state = tk.NORMAL)
    if name in fruit_images:
        image = Image.open(fruit_images[name])
        image = image.resize((50,50))
        photo = ImageTk.PhotoImage(image)
        image_label.config(image = photo)
        image_label.image = photo
    else:
        image_label.config(image="", text="No image")
        image_label.image = None

    product_info.delete("1.0", tk.END)
    product_info.insert(tk.END,description)


    product_info.configure(state=tk.DISABLED)

listbox.bind("<<ListboxSelect>>",select_product)


product_info = tk.Text(window,height = 50,width = 50, font = ('Arial',20))
product_info.pack(side = "left", padx = 10, pady = 10)
image_label = tk.Label(window,height = 50, width = 50)
image_label.pack(side = "left", padx = 20, pady = 10)

window.mainloop()