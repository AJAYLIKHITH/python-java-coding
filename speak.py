import win32com.client 
speaker = win32com.client.Dispatch("SAPI.SpVoice") 
b=eval(input("Enter the list of names to give shoutout to "))
for i in b:
    s = f"shout out to {i}"
    speaker.Speak(s) 
speaker.speak("dhann yaa vada galu")
print("thank you!")
