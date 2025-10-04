#Install all the libraries needed
#create a function that collects a text or link and converts it to qrcode
#save the qr code as an image in desktop
#run the function
#QR code generator + display it inside a Tkinter window.
#We’ll use the qrcode library to generate the QR, then PIL (Pillow) to convert it into an image Tkinter can show.Download button so you can save the QR as a PNG file.


import tkinter as tk
from tkinter import filedialog, messagebox   #We’ll use filedialog.asksaveasfilename to let the user choose the location.
from PIL import Image, ImageTk
import qrcode

# Global variable to hold the QR image
qr_img = None



# Function to generate and show QR
def generate_qrcode():

    global qr_img  #(Without global, Python would think it’s a new local variable inside this function).

    url = input_box.get()  #get url from inputbox

    if not url:
        messagebox.showwarning("Warning:","Enter link or text")
        return
    
    # Generate QR code
    qr = qrcode.QRCode(
        version = 1,
        error_correction = qrcode.constants.ERROR_CORRECT_L,
        box_size=8,
        border=4,
    )

    qr.add_data(url)
    qr.make(fit=True) #Compile the data into a QR Code array.
    qr_img = qr.make_image(fill_color="black",back_color="white")  #Make an image from the QR Code data.If the data has not been compiled yet, make it first.
    #qr_img.save("qrcode.png")   # Optional: save as file
    
     # Convert image for Tkinter
    tk_img = ImageTk.PhotoImage(qr_img)

    #update qr_label
    qr_label.config(image=tk_img)
    qr_label.image = tk_img     # keep a reference
    #Tkinter images (PhotoImage) disappear if Python garbage-collects them.That’s why we must keep a reference:



    

# Function to download QR
def download_qr():
    global qr_img   #(Without global, Python would think it’s a new local variable inside this function).

    if qr_img is None:
        messagebox.showwarning("Waring:","generate a QR code first!")
        return 
            
     #Ask file location
    file_path = filedialog.asksaveasfilename(defaultextension=".png",filetypes=[("PNG files","*.png"), ("All files", "*.*")]) #If the user doesn’t type an extension, it automatically adds .png.
        #Opens a “Save As” dialog box, letting the user choose:
        #File name
        #Location (desktop, downloads, etc.)
        #File type (.png) or other files
        #return file location

    if file_path: #file loaction
        qr_img.save(file_path)  #Saves the QR code image to the chosen location in PNG format.
        messagebox.showinfo("saved", f"QR Code saved at {file_path}")
    

        

    

# ----GUI----
# Tkinter window
root = tk.Tk()
root.title("QRcode_Generator")
root.geometry("500x600")
root.resizable(False,False)

#text
text_label = tk.Label(root, text="Enter url:",font = ("Arial",14,"bold"))
text_label.pack(pady=5) 

# Entry box for input
input_box = tk.Entry(root,font = ("Arial", 14), justify = "center")
input_box.pack(pady=5)

# Button
search_btn = tk.Button(root, text= "Generate qrcode", font = ("Arial",12,"bold"), bg="blue", fg = "white",relief = "flat", command = generate_qrcode)
search_btn.pack(pady=10)

# Label to show QR code
qr_label = tk.Label(root,bd=0)
qr_label.pack(pady=20)

download_btn = tk.Button(root, text="Save",font = ("Arial",12), bg="green", fg="white", relief = "raised",command=download_qr)
download_btn.pack(pady=20)
#download_btn.pack(side="left")



root.mainloop()