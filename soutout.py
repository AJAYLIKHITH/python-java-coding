import pyttsx3 as p
a=p.init()
voices=a.getProperty('voices')
a.setProperty('voice', voices[0].id)
a.setProperty('rate',150)
a.setProperty('volume',1)
b=eval(input("Enter the list of names to give shoutout to "))
for i in b:
    text_to_say=f"Shout out to {i}!"
    a.say(text_to_say)
    a.runAndWait()
print("Everyone has been given a shoutout")