from tkinter import *
from tkinter import ttk
import pyttsx3
import threading

################### Initialize window ####################

root = Tk()
root.geometry('400x350')
root.resizable(0, 0)
root.config(bg='ghost white')
root.title('Ashimon - TEXT_TO_SPEECH')

################### pyttsx3 setup ####################

engine = pyttsx3.init()
voices = engine.getProperty('voices')

# default voice
selected_voice_id = voices[0].id


def set_voice(event=None):
    global selected_voice_id
    choice = voice_choice.get()
    for voice in voices:
        if choice.lower() in voice.name.lower():
            selected_voice_id = voice.id
            break


engine.setProperty('rate', 170)  # speed

################### UI ####################

Label(root, text='TEXT TO SPEECH', font='arial 20 bold', bg='white smoke').pack(pady=10)
Label(root, text='Ashimon', font='arial 15 bold', bg='white smoke').pack(side=BOTTOM)

Label(root, text='Enter Text', font='arial 15 bold', bg='white smoke').place(x=20, y=60)

Msg = StringVar()
entry_field = Entry(root, textvariable=Msg, width=50)
entry_field.place(x=20, y=100)

# Voice selection dropdown
Label(root, text='Select Voice:', font='arial 12 bold', bg='white smoke').place(x=20, y=140)
voice_options = []
for voice in voices:
    if "female" in voice.name.lower():
        voice_options.append(voice.name)
    elif "male" in voice.name.lower():
        voice_options.append(voice.name)

if not voice_options:
    voice_options = [voice.name for voice in voices]

voice_choice = StringVar()
voice_choice.set(voice_options[0])
dropdown = ttk.Combobox(root, textvariable=voice_choice, values=voice_options, state='readonly')
dropdown.place(x=130, y=140)
dropdown.bind("<<ComboboxSelected>>", set_voice)


################### Functions ##############################

def speak_text(text):
    engine.setProperty('voice', selected_voice_id)
    engine.say(text)
    engine.runAndWait()


def Text_to_speech():
    message = Msg.get().strip()
    if message == "":
        message = "Please enter some text"

    # Run TTS in a separate thread so Tkinter doesn't freeze
    t = threading.Thread(target=speak_text, args=(message,))
    t.start()


def Reset():
    engine.stop()
    Msg.set("")
    entry_field.focus_set()


def Exit():
    engine.stop()
    root.destroy()


################### Buttons ##############################

Button(root, text="PLAY", font='arial 15 bold', command=Text_to_speech, width=6).place(x=25, y=200)
Button(root, text='RESET', font='arial 15 bold', command=Reset, width=6).place(x=140, y=200)
Button(root, text='EXIT', font='arial 15 bold', command=Exit, bg='OrangeRed1', width=6).place(x=255, y=200)

################### Run ##############################

root.mainloop()
