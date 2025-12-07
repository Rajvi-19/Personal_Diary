from tkinter import *
from datetime import datetime as dt
import json
import os
def mood_tracker(usr=None):

    root = Tk()
    root.title("Mood Calendar")
    root.geometry('1130x600')
    root.configure(background="white")
    Label(root, text="Mood Calendar", font=('Arial', 30, "bold"),background='white').grid(row=0, column=0,columnspan=6)
    canvas = Canvas(root, width=1130, height=500,background='white')
    canvas.grid(row=1, column=0,columnspan=6, sticky='news')

    rectangles = {}

    if usr:
        directory_path = os.path.join("C:\diary_users",usr)
        record = os.path.join(directory_path, "Mood_Record.json")
    else:
        record = "Mood_Record.json"
        
    
    def save_state():

        state = {str(key): canvas.itemcget(rect, 'fill') for key, rect in rectangles.items()}
        with open(record, 'w') as f:
            json.dump(state, f)

    def load_state():

        try:
            with open(record, 'r') as f:
                state = json.load(f)
                for key, color in state.items():
                    year, month, day = map(int, key.strip('()').split(', '))
                    if (year, month, day) in rectangles:
                        rect = rectangles[(year, month, day)]
                        canvas.itemconfig(rect, fill=color)
        except FileNotFoundError:
            pass


    def create_boxes():

        x, y = 20, 20
        box_width = 30
        box_height = 30
        padding = 4
        year = dt.now().year
        
        for month, days in {1: 31, 2: 29, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}.items():
            for day in range(0, days + 1):
                    
                if day == 0:
                    rect = canvas.create_rectangle(x, y, x + box_width, y + box_height,outline="White",fill="Skyblue", width=2)
                    canvas.create_text(x + box_width / 2, y + box_height / 2, text=month)
                    

                else:
                    canvas.create_text(x + box_width / 2, y + box_height / 2, text=str(day))
                    rect = canvas.create_rectangle(x, y, x + box_width, y + box_height, outline='black', width=2)

                rectangles[(year,month, day)] = rect
                x += box_width + padding
                
            x = 5
            y += box_height + padding



    def change_color(color):

        date = dt.now()
        month = date.month
        day = date.day
        year = date.year
        rect = rectangles[(year, month, day)]
        canvas.itemconfig(rect, fill=color)
        save_state()

    def moods(x):

        if x == 'Fantastic':
            change_color('gold')
        elif x == 'Great':
            change_color('lime green')
        elif x == 'Good':
            change_color('turquoise1')
        elif x == 'Okay':
            change_color('turquoise3')
        elif x == 'Down':
            change_color('Slateblue1')
        elif x == 'Depressed':
            change_color('Red2')
        
    create_boxes()
    load_state()

    Button(root, text='Fantastic',background='gold', width=10, height=2,command=lambda x='Fantastic' : moods(x)).grid(row=2, column=1,columnspan=6)
    Button(root, text='Great',background='lime green', width=10, height=2,command=lambda x='Great' : moods(x)).grid(row=2, column=2,columnspan=6)
    Button(root, text='Good',background='turquoise1', width=10, height=2,command=lambda x='Good' : moods(x)).grid(row=2, column=3,columnspan=6)
    Button(root, text='Okay',background='turquoise3', width=10, height=2,command=lambda x='Okay' : moods(x)).grid(row=2, column=4,columnspan=6)
    Button(root, text='Down',background='Slateblue1', width=10, height=2,command=lambda x='Down' : moods(x)).grid(row=2, column=5,columnspan=6)
    Button(root, text='Depressed',background='red2', width=10, height=2,command=lambda x='Depressed' : moods(x)).grid(row=2, column=6,columnspan=6)
    root.mainloop()

if __name__ == '__main__':
    mood_tracker()