class Phone:
    def charge(self):
        print("Charging with a standard cable")
class WirelessPhone:
    def charge(self):
        print("Charging wirelessly on a pad")
p1=Phone()
p2=WirelessPhone()
p1.charge()
p2.charge()

# import pyttsx3
# engine=pyttsx3.init()
# engine.say("Welcome to Python")
# engine.runAndWait()

# import pyttsx3
# engine = pyttsx3.init()
# name = input("Enter your name: ")
# message = "Welcome " + name
# print(message)
# engine.say(message)
# engine.runAndWait()

import pyttsx3
engine = pyttsx3.init()
file = open("programs\\message.txt", "r")
data = file.read()
file.close()
print(data)
engine.say(data)
engine.runAndWait()