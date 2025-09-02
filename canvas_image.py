import tkinter

root = tkinter.Tk()  

root.title("キャンバスに画像を表示")

cvs = tkinter.Canvas(root, width=540, height=720)   

cat = tkinter.PhotoImage(file="Shep5.png")

cvs.create_image(270, 360, image=cat)  

cvs.pack()

root.mainloop()
