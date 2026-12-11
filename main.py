# main
# Lieliski! Izdevās


"""

1. Ar ko sāksim? Domāju veidot ar tinkercard vai ir kas ar ko vieglāk izveidot
Hmm, par to vēl tik daudz nesanāca padomāt. Man tagad ir steidzamāk citi darbi, 
jāgatavojas braukšanai ar vilcienu.
Ātri gan derētu veikt vienu testu, kur aiztaisu sava datora monitoru.
Gribu zināt, vai varēsi turpināt.

👍 Pamēģini
Labi, pa to laiku lasīšu vadlīnijas, un padomāšu, ar ko ir jāsāk
Man ir jāizlasa vadlīnijas...
Redzu semestra darba mapi ar main failu

Python bibliotēkas (Claude pavaicātas):
Pillow (PIL)
imageio
OpenCV
scikit-image
SciPy (scipy.ndimage)

tinker, kā gui

Tēmas apraksts
Lēts Photoshop. Izveidot programmu ar grafisko saskarni, ar kuras palīdzību var ielasīt attēlus
un ar peles kursoru iezīmēt kādu attēla apgabalu. Programma veic iezīmētās attēla daļas krāsu
statistisko analīzi: parāda pikseļu gaišuma (luminosity) histogrammu un vidējo krāsu.

Galvenās funkcijas:

attēlu ielasīšana (ir)
attēla apgabala iezīmēšana (ir)
iezīmētā attēla apgabala krāsu statistiskā analīze (pikseļu gaišuma histogramma un vidējā krāsa)


https://www.geeksforgeeks.org/python/opencv-python-program-analyze-image-using-histogram/
https://www.geeksforgeeks.org/python/image-processing-with-scipy-and-numpy-in-python/
https://stackoverflow.com/questions/55636313/selecting-an-area-of-an-image-with-a-mouse-and-recording-the-dimensions-of-the-s
https://www.geeksforgeeks.org/python/browse-upload-display-image-in-tkinter/
https://stackoverflow.com/questions/22159160/python-calculate-histogram-of-image

https://matplotlib.org/stable/gallery/user_interfaces/embedding_in_tk_sgskip.html
https://matplotlib.org/stable/gallery/user_interfaces/embedding_in_tk_sgskip.html
https://www.geeksforgeeks.org/python/find-most-used-colors-in-image-using-python/

Dokumentācijas:
https://docs.python.org/3/library/tkinter.html
https://matplotlib.org/3.5.0/api/figure_api.html?highlight=subplots#matplotlib.figure.Figure.subplots
"""


import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import cv2
import matplotlib.pyplot as plt
import numpy as np
# Implement the default Matplotlib key bindings.
from matplotlib.backend_bases import key_press_handler
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure

topx, topy, botx, boty = 0, 0, 0, 0 # Koordināšu vieta atlases tasnstūrim
rect_id = None # taisnstūra identitātes mainīgais
rect_img = None
img = None
t = None

def most_common_used_color(img):
    img = img.convert("RGB")
    # Get width and height of Image
    width, height = img.size

    # Initialize Variable
    r_total = 0
    g_total = 0
    b_total = 0

    count = 0

    # Iterate through each pixel
    for x in range(0, width):
        for y in range(0, height):
            # r,g,b value of pixel
            r, g, b = img.getpixel((x, y))

            r_total += r
            g_total += g
            b_total += b
            count += 1

    return (r_total/count, g_total/count, b_total/count)

def pixel_histogramm(): # F-ja histogrammas izveidei katrai krāsai
    #print(rect_img.size) # Pārbaude
    if rect_img is None:
        #print("Vispirms iezīmē attēla apgabalu!")
        tk.messagebox.showerror(message = "Vispirms iezīmē attēla apgabalu!")
        return

    new_window = tk.Toplevel(root)
    new_window.wm_title("RGBA histogramma")

    common_color = most_common_used_color(rect_img)

    img = np.asarray(rect_img.convert("RGBA"))

    #print("Masīva izmēri:", img.shape)
    #print("Datu tips:", img.dtype)
    #print("Pirmais pikselis:", img[0, 0])

    #print("Masīva izmēri:", img.shape)
    #print("Datu tips:", img.dtype)
    #print("Pirmais pikselis:", img[0, 0])

    # Izrāda datus par iezīmēto apgabalu
    data_label = tk.Label(new_window, text = f"Masīva izmēri: {img.shape}\n Datu tips: {img.dtype}\n Pirmais pikselis {img[0, 0]}")
    data_label.pack(side=tk.RIGHT)


    colors = ('r', 'g', 'b', 'gray')
    names = ('Red', 'Green', 'Blue', 'Alpha')

    fig = Figure(figsize=(6, 8), layout="constrained")
    axes = fig.subplots(4,1)
    for i, col in enumerate(colors):
        hist = cv2.calcHist([img], [i], None, [256], [0, 256])
        #axes = fig.subplots(1, i)
        axes[i].plot(hist, color=col)
        axes[i].set_xlim(0, 255)
        axes[i].set_title(names[i])
        
    fig.suptitle("RGBA Color Histogram")
    fig.supxlabel("Pixel Intensity")
    fig.supylabel("Frequency")

    label = tk.Label(master=new_window, text=f"Vidējā krāsa: {common_color}")
    
    graph_canvas = FigureCanvasTkAgg(fig, master=new_window)  # A tk.DrawingArea.
    graph_canvas.draw()

    save_button = tk.Button(
    master=new_window,
    text="Save graph",
    command=lambda: fig.savefig("RGBA.pdf")
    )
    save_button.pack(side=tk.BOTTOM)
    label.pack(side=tk.BOTTOM)
    graph_canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

def mouse_pos(event): # Kursora pozīciju  noteikšana
    global topy, topx
    topx, topy = event.x, event.y

def update_rec(event): # Koordinātu iegūšana un jauna taisnstūra zīmēšana
    global rect_id, coord_label
    global topy, topx, botx, boty

    botx, boty = event.x, event.y # Koordinātu zīmēšana
    canvas.coords(rect_id, topx, topy, botx, boty) # Koordinātu atjaunošana

def finish_rec(event):
    global rect_img, botx, boty, coord_label

    botx, boty = event.x, event.y

    left = min(topx, botx)
    right = max(topx, botx)
    upper = min(topy, boty)
    lower = max(topy, boty)

    # Koordinātu ierobežošana attēla robežās
    left = max(0, min(left, img.width))
    right = max(0, min(right, img.width))
    upper = max(0, min(upper, img.height))
    lower = max(0, min(lower, img.height))

    # Pārbauda, vai iezīmētais apgabals nav tukšs
    if right > left and lower > upper:
        rect_img = img.crop((left, upper, right, lower))

        #Izgriestā attēla koordināšu parādīšanai
        try:
            coord_label.destroy()
        except (NameError, AttributeError):
            coord_label = tk.Label(root, text = f"Izgrieztā attēla izmērs: {rect_img.size}")
            coord_label.pack(side=tk.BOTTOM)
            coord_label.destroy()
        finally:
            coord_label = tk.Label(root, text = f"Izgrieztā attēla izmērs: {rect_img.size}")
            coord_label.pack(side=tk.BOTTOM)
        
        #print("Izgrieztā attēla izmērs:", rect_img.size)
    else:
        rect_img = None
        canvas.coords(rect_id, 0, 0, 0, 0)
        tk.messagebox.showerror(message = "Nav iezīmēts derīgs apgabals!")
        #print("Nav iezīmēts derīgs apgabals!")


def findFiles(): # Funkcija attēla ielādei
    global canvas, rect_id, rect_img, topx, topy, botx, boty, img, coord_label, width, height
    try:
        coord_label.destroy()
    except:
        pass
    fileTypes = [("Image files", "*.png;*.jpg;*.jpeg")] # Atļautie failu paplašinājumi
    path = tk.filedialog.askopenfilename(filetypes=fileTypes)
    # if file is selected
    if len(path): # Pārbaude, vai ir atlasīts fails
        img = Image.open(path) # Attēla faila atvēršana
        img = img.resize((img.size[0]//6, img.size[1]//6)) # Izmēra iestatīšana
        pic = ImageTk.PhotoImage(img) # Veids, kā tkinter iegūst attēlu
        
        # re-sizing the app window in order to fit picture
        # and buttom
        width = img.size[0]
        height = img.size[1]
        wh = str(int(width))+"x"+str(int(height))
        root.geometry(wh) # Izmēri attēlam

        
        # Molberts attēlam
        
        try: #Pārbauda, vai nav pirms uzzīmēts
            canvas.destroy()
        except:
            canvas = tk.Canvas(root, width = width, height = height, borderwidth=0, highlightthickness=0)
            canvas.pack(expand=True) # Lai mainītos izmēri iezīmēšanas taisnstūrim
            canvas.img = pic # Izmantotā bilde
            canvas.create_image(0, 0, image=pic, anchor=tk.NW) # Bildes izveidošanai
            rect_id = canvas.create_rectangle(topx, topy, topx, topy, dash=(2,2), fill='', outline='white')
            canvas.bind('<Button-1>', mouse_pos) # F-ja peles pozīcijas noteikšanai
            canvas.bind('<B1-Motion>', update_rec) # Iezīmētā taisnstūra pārrakstīšana
            canvas.bind('<ButtonRelease-1>', finish_rec) # Peles pogas atlaišanai
            canvas.destroy()   
        finally: # Lai beigās parādītos
            canvas = tk.Canvas(root, width = width, height = height, borderwidth=0, highlightthickness=0)
            canvas.pack(expand=True) # Lai mainītos izmēri iezīmēšanas taisnstūrim
            canvas.img = pic # Izmantotā bilde
            canvas.create_image(0, 0, image=pic, anchor=tk.NW) # Bildes izveidošanai
            rect_id = canvas.create_rectangle(topx, topy, topx, topy, dash=(2,2), fill='', outline='white')
            canvas.bind('<Button-1>', mouse_pos) # F-ja peles pozīcijas noteikšanai
            canvas.bind('<B1-Motion>', update_rec) # Iezīmētā taisnstūra pārrakstīšana
            canvas.bind('<ButtonRelease-1>', finish_rec) # Peles pogas atlaišanai

        rect_img = None       

    # if no file is selected, then we are displaying below message
    else:
        #print("No file is chosen !! Please choose a file.")
        tk.messagebox.showerror(message = "No file is chosen !! Please choose a file.")

root = tk.Tk() # Iesāk programmu
root.title("Lētais fotoshops") # Programmas nosaukums
root.geometry("660x660") # Programmas izmēri

historgammButton = tk.Button(root, text="Pikseļu histogramma", command = pixel_histogramm)
historgammButton.pack(padx = 10, pady=10)


# defining our upload buttom
uploadButton = tk.Button(root, text="Izvēlēties attēlu", command=findFiles) # Poga ar nosaukumu
uploadButton.pack(side=tk.BOTTOM, padx = 20, pady=20)# Papildus izsaukšanai nepieciešamās koordinātes


root.mainloop() #Cikls
