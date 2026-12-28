import tkinter as tk 
import PIL.ImageGrab as ImageGrab
import predict 

app = tk.Tk()
app.geometry("400x400")

def get_x_and_y(event):
    global lasx, lasy
    lasx, lasy = event.x, event.y

def draw_smth(event):
    global lasx, lasy
    canvas.create_line((lasx, lasy, event.x, event.y), 
                      fill='white', 
                      width=10)
    lasx, lasy = event.x, event.y

def saveImage():

    x = app.winfo_rootx()+30
    y = app.winfo_rooty()+30

    img = ImageGrab.grab(bbox=(x,y,x+360,y+360))
    img.save('image.png')

    prediction = predict.predict('image.png')
    
    canvas.delete("all")

    canvas.create_text(50,10, text=f"prediction: {prediction}", fill="white",justify= 'left' )




canvas = tk.Canvas(app, bg='black')
canvas.pack(anchor='nw', fill='both', expand=1)

btn = tk.Button(canvas, text = 'Predict .', 
                command = saveImage) 

btn.pack(side = 'top')  

canvas.bind("<Button-1>", get_x_and_y)
canvas.bind("<B1-Motion>", draw_smth)

app.mainloop()
