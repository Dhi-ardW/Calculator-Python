import tkinter

# button
button_visual = [
    ["AC", "+/-", "%", "÷"],
    ["1", "2", "3", "×"],
    ["6", "5", "4", "-"],
    ["7", "8", "9", "+"],
    ["√", "0", ".", "="],
]

right_symbol = ["÷", "×", "-", "+", "="]
top_symbol = ["AC", "+/-", "%"]

row_count = len(button_visual) #ada 5 baris
column_count = len(button_visual[0]) # ada 4 column  


# warna
color_primary = "#708993"
color_secondary = "#FF9305"
color_delete = "#DD0303"
color_light = "#F9F5F0"
color_dark = "#2B2A2A"


# windows
window = tkinter.Tk() #create the widow 
window.title("Calculator")
window.resizable(False, False)

# edit tampilan frame 
frame = tkinter.Frame(window)
label = tkinter.Label(frame, text="0", font=("Arial", 45), foreground=color_dark, background=color_light, anchor="e", width=column_count)

label.grid(row=0, column=0, columnspan=column_count, sticky="we")

#variabel untuk ambil input
# A = "0"
# operation = None
# B = None

#function AC untuk menghapus semua input dan menggantinya menjadi 0
def clear_all():
    global A, B, operation
    A = "0"
    operation = None
    B = None


#function operation aritmatika
def  button_clicked(value) :

    if value in right_symbol:
        pass
    elif value in top_symbol: # fungsi setiap tombol di baigan atas 
        if value == "AC":
            clear_all()
            label["text"] = "0"  #membuat data kembali menjadi 0
        elif value == "+/-" :
            result = float(label["text"]) * -1
            label ["text"] = str(result)
        elif value == "%" :
            pass
            
    else : #untuk mengubah isi jika kosong atau ./setengah contoh (5.5)
        if value == "." :
            if value not in label["text"]:
                label["text"] += value
        elif value  in "0123456789" :
            if label ["text"] == "0" :
                label ["text"] = value #ubah jadi Nol
            else : 
                label ["text"] += value # gabung angka dengan nol jika puluhan


for row in range(row_count) :
    for column in range(column_count):
        value =  button_visual[row][column]
        button = tkinter.Button(frame,  text=value, font=("Arial", 30), width=column_count-1, height=1, command=lambda value=value: button_clicked(value))

        # warna simbol 
        if value in top_symbol :
            button.config(foreground=color_light, background=color_primary)
        elif value in right_symbol :
            button.config(foreground=color_light, background=color_secondary)
        else :
            button.config(foreground=color_light, background=color_dark)

        button.grid(row=row+1, column=column)       

frame.pack()

# code agar windows/layar calculator muncul ditengah 
window.update() #update window setiap kali dibuka atau pertama kali dibuka
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))

#gabungan semua variabel agar layar calculator ditengah
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop()