from tkinter import*

wind = Tk()
wind.title('ChatBot')
wind.geometry('600x600')
wind.configure(bg='#0084ff')
xi = 0
yi = 0
def send_message():
    global yi
    u = user_entry.get()
    user = Label(chat_bg,height=1,width=64,bg='#a6a6a6', fg= 'black',text=u+' <You ',font=12,anchor= 'w')
    user.place(x=xi,y=yi )
    if 'hello' in u:
        bot = Label(chat_bg,height=1,width=64,bg='#a6a6a6', fg= 'black',text=' Bot> Hello',font=12,anchor='w')
        bot.place(x=xi,y=yi+25 )
    elif 'is anay good boy' in u:
        bot = Label(chat_bg,height=1,width=64,bg='#a6a6a6', fg= 'black',text=' Bot> yes, he is a good boy',font=12,anchor='w')
        bot.place(x=xi,y=yi+25 )

    elif 'are you sure' in u:
        bot = Label(chat_bg,height=1,width=64,bg='#a6a6a6', fg= 'black',text=' Bot> yes,i am sure',font=12,anchor='w')
        bot.place(x=xi,y=yi+25 )

    elif 'hahaha' in u:
        bot = Label(chat_bg,height=1,width=64,bg='#a6a6a6', fg= 'black',text=' Bot> why are you laughing',font=12,anchor='w')
        bot.place(x=xi,y=yi+25 )

    elif 'is virika good girl' in u:
        bot = Label(chat_bg,height=1,width=64,bg='#a6a6a6', fg= 'black',text=' Bot> yes she is good girl',font=12,anchor='w')
        bot.place(x=xi,y=yi+25 )

    elif 'can i ask you one question'in u:
        bot = Label(chat_bg,height=1,width=64,bg='#a6a6a6', fg= 'black',text=' Bot> yes ask please',font=12,anchor='w')
        bot.place(x=xi,y=yi+25 )
    
    elif 'meet he is ojas bhaiya'in u:
        bot = Label(chat_bg,height=1,width=64,bg='#a6a6a6', fg= 'black',text=' Bot> hi ojas its pleasure to meet you😊',font=12,anchor='w')
        bot.place(x=xi,y=yi+25 )

    elif 'help me'in u:
        bot = Label(chat_bg,height=1,width=64,bg='#a6a6a6', fg= 'black',text=' Bot> what do you want to drink coffee or tea 😊',font=12,anchor='w')
        bot.place(x=xi,y=yi+25 )

    elif 'nothing'in u:
        bot = Label(chat_bg,height=1,width=64,bg='#a6a6a6', fg= 'black',text=' Bot> okay ! have a good day.bye bye',font=12,anchor='w')
        bot.place(x=xi,y=yi+25 )

    
    elif ' ayan good boy'in u:
        bot = Label(chat_bg,height=1,width=64,bg='#a6a6a6', fg= 'black',text=' Bot> yes she is good boy ',font=12,anchor='w')
        bot.place(x=xi,y=yi+25 )

    
    elif 'shweta is a pretty girl'in u:
        bot = Label(chat_bg,height=1,width=64,bg='#a6a6a6', fg= 'black',text=' Bot> yes and also cook good food💖 ',font=12,anchor='w')
        bot.place(x=xi,y=yi+25 )
    
    elif 'kanak is a good women'in u:
        bot = Label(chat_bg,height=1,width=64,bg='#a6a6a6', fg= 'black',text=' Bot> no ',font=12,anchor='w')
        bot.place(x=xi,y=yi+25 )














    else:
        bot = Label(chat_bg,height=1,width=64,bg='#a6a6a6', fg= 'black',text=' Bot> Do not understand',font=12,anchor='w')
        bot.place(x=xi, y=yi+25 )
    yi+=50


    

hcb_text = Label(height=2,width=19,bg='#0084ff', text='Bro ChatBot',font=('Impact',20),fg='white')
hcb_text.place(x=200,y=5)
chat_bg = Frame(height=420,width=500, bg='#f5f5f5')
chat_bg.place(x=10,y=80)
entry_bg = Frame(height=60,width=500,bg='white')
entry_bg.place(x=10,y=520)
sendbtn_bg = Frame(height=60, width=65, bg='white')
sendbtn_bg.place(x=525,y=520)
def on_enter(e):
    user_entry.delete(0,'end')
    user_entry.config(fg='black')
def on_leave(e):
    n = user_entry.get()
    user_entry.config(fg='#5c5a5a')
    if n == ''or n == ' ':
        user_entry.insert(0,'enter message...')
        user_entry.config(fg='#5c5a5a')
user_entry = Entry(entry_bg, width=32, bg='white' , font=('Helvectica', 20),relief=FLAT,border=0)
user_entry.place(x=10,y=13)
user_entry.insert(0,'Enter message...')
user_entry.config(fg='#5c5a5a')
user_entry.bind("<FocusIn>",on_enter)
user_entry.bind("<FocusOut>", on_leave)
send_button= Button(sendbtn_bg,height=1,width=3,bg='#0084ff',text='*',font=('helvectica',20),
                    activeforeground='white',fg='white',relief=FLAT,border=0,
                    activebackground='#0084ff',command=send_message)
send_button.place(x=5,y=4)


wind.mainloop()