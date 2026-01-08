


from depends.dependencies import *
from time import sleep
import string

# A check
def press_n_release(c):
    if len(c) == 1 and c in string.ascii_letters:
        a = ord(c.upper())
        print(a)
        innerFunc(a)
    else:
        print("Not character")


def innerFunc(hexC):
    user32 = ctypes.windll.user32
    kernel32 = ctypes.windll.kernel32

    if ctypes.sizeof(ctypes.c_void_p) == 8:
        WPARAM  = ctypes.c_uint64
        LRESULT = ctypes.c_int64
        LPARAM = ctypes.c_uint64
    else:
        WPARAM  = ctypes.c_ulong
        LPARAM  = ctypes.c_long
        LRESULT = ctypes.c_long

    ULONG_PTR = ctypes.c_uint64


    """
    INPUT STRUCTURE

    """
    class HARDWAREINPUT(ctypes.Structure):
        _fields_ = [
            ("uMsg", DWORD),
            ("wParamL", WORD),
            ("wParamH", WORD)
        ]

    class KEYBDINPUT(ctypes.Structure):
        _fields_ = [
            ("wVk", WORD),
            ("wScan", WORD),
            ("dwFlags", DWORD),
            ("time", DWORD),
            ("dwExtraInfo", ULONG_PTR)
        ]

    class MOUSEINPUT(ctypes.Structure):
        _fields_ = [
            ("dx", ctypes.c_long),
            ("dy", ctypes.c_long),
            ("mouseData", DWORD),
            ("dwFlags", DWORD),
            ("time", DWORD),
            ("dwExtraInfo", ULONG_PTR)
        ]

    class UNIONINPUT(ctypes.Union):
        _fields_ = [
            ("mi", MOUSEINPUT),
            ("ki", KEYBDINPUT),
            ("hi", HARDWAREINPUT)
        ]

    class INPUT(ctypes.Structure):
        _fields_ = [
            ("type", DWORD),
            ("union", UNIONINPUT)
        ]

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
