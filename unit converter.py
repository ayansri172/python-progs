# importing the modules
import tkinter as tk
import tkinter.font as font
from functools import partial
from tkinter import messagebox
from tkinter import ttk
from tkinter import StringVar

# creating the window
window =tk.Tk()
window.geometry('500x600')
window.title('AYAN UNIT CONVERETR')
window.configure(bg = 'peach puff2')

#creating the fonts
font1 = font.Font(family = 'helvetica',size='30')
font2 = font.Font(family = 'helvetica',size='10')
font3 = font.Font(family = 'helvetica',size='20')

#The textvariable
number_from = StringVar


# All the function
# Fromfunc function
def fromfunc(event):
    global result_from
    result_from = event.widget.get()
    print(result_from)

# Tofunc function
def tofunc(event):
    global result_to
    result_to = event.widget.get()
    print(result_to)

# the answer function
def answer():
    pass

# Selected function
def selected(event):
    unit = event.widget.get()
    if unit == 'Volume':
        fromdd['values'] =  ('Cubic meter',
                             'Cubic foot',
                             'Liters',
                             'Cubic centimeters')
        
        todd['values'] = ('Cubic meter',
                            'Cubic foot',
                            'Liters',
                            'Cubic centimeters')
        
    elif unit == 'Length':
        fromdd['values'] = ('millimeter',
                            'centimeters',
                            'decimeter',
                            'meters',
                            'kilometer')
        
        todd['values'] = ('millimeter',
                          'centimeters',
                          'decimeter',
                          'meters',
                          'kilometer')
    elif unit == 'Mass':
        fromdd['values'] = ('milligrams',
                            'centigrams',
                            'decigrams',
                            'kilograms',)
    



# creating unit converter label
main = tk.Label(window,text = 'Unit Converter',bg='peach puff2',fg='blue')
main['font'] = font1
main.place(relx = '0.48',rely = '0.1', anchor='center')

# creating the unit label
unit= tk.Label(window,text= 'unit -:',bg= 'peach puff2')
unit[ 'font'] = font2
unit.place(relx= '0.25', rely='0.28')


# creating the main combobox
n = StringVar()
unitdd = ttk.Combobox(window,width= '35', textvariable = n)
 
 # Values
unitdd['values'] = ('Volume',
                    'Length',
                    'Mass')

unitdd.place(relx='0.57',rely= '0.3', anchor = 'center')
unitdd.current()
unitdd.bind('<<ComboboxSelected>>',selected)
# Creating the from label
label_from = tk.Label(window,text= 'From :-',bg = 'peach puff2')
label_from['font'] = font2
label_from.place(relx= '0.238',rely = '0.37')

# creating the fromdd
f = StringVar
fromdd =ttk.Combobox(window,width ='35',textvariable = f )

fromdd.place(relx='0.57' ,rely='0.37', anchor='center')
fromdd.current()
fromdd.bind('<<ComboboxSelected>>',fromfunc)

# creating the num_from entry
num_from = tk.Entry(window,width=10,textvariable=number_from)
num_from.place(relx = '0.82',rely='0.37')

# creating the to label
to = tk.Label(window,text= 'To -:',bg= 'peach puff2')
to['font'] = font2
to.place(relx= '0.268',rely='0.45')

# creating the to drop down
t = StringVar()
todd = ttk.Combobox(window,width= 35,textvariable=t)


todd.place(relx= '0.57',rely='0.47',anchor='center')
todd.current()
todd.bind('<<ComboboxSelected>>',tofunc)

# creating the result label
result = tk.Label(window,text= '',bg='white',width=20)
result['font'] = font3
result.place(relx='0.21',rely='0.6')

# Creating the get answer button
get_answer = tk.Button(window,text= 'Get answer',bg='cyan2',command = answer)
get_answer['font'] = font2
get_answer.place(relx= '0.46', rely = '0.7') 

# creating the art label
art = tk.Label(window,text='The Art of Programming',bg='peach puff2',fg='blue')
art['font'] = font3
art.place(relx= '0.21',rely='0.9')


#creating main loop
window.mainloop()

