from depends.dependencies import *
import string


"""
====================================
        KEYBOARD SIMULATIONS
====================================
"""
def press_n_release(c):
    if len(c) == 1 and c in string.ascii_letters:
        a = ord(c.upper())
        innerFunc(a)
    else:
        print("Not character")

def innerFunc(hexC):
    """
    INPUT STRUCTURE

    """
    

    inp = (INPUT * 1)()

    inp[0].type = v.INPUT_KEYBOARD
    inp[0].union.ki = KEYBDINPUT(
        wVk = hexC,
        wScan = 0,
        dwFlags = 0,
        time = 0,
        dwExtraInfo = 0
    )

    user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))

    inp[0].union.ki.dwFlags = KEYEVENTF_KEYUP
    user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))
