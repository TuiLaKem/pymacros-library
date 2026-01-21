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


"""
====================================
        UNHOOK EVERYTHING
====================================
"""
def quitTracking():
    user32.PostQuitMessage(0)


"""
====================================
            TRACKERS
====================================

"""

def trackKeyboard():
    
    @LLKP
    def LowLevelKeyboardProc(nCode, wParam, lParam):
        if nCode == HC_ACTION:
            keyboardStruct = ctypes.cast(lParam, ctypes.POINTER(KBDLLHOOKSTRUCT)).contents

            match wParam:
                case v.WM_KEYUP:
                    if keyboardStruct.vkCode >= 60 and keyboardStruct.vkCode <= 90:
                        print(f"pressed: {chr(keyboardStruct.vkCode)}")
                    if chr(keyboardStruct.vkCode) == 'V':
                        quitTracking()

        return ctypes.windll.user32.CallNextHookEx(None, nCode, wParam, lParam)






    """
    Setup window hooks for any global mouse event, then call the function LowLevelMouseProc in thread 0
    """
    hook = user32.SetWindowsHookExW(
        WH_KEYBOARD_LL, 
        LowLevelKeyboardProc,
        0,
        0 #Thread 
    )
    if not hook:
        raise ctypes.WinError()


    """
    Setup and start message loop
    """
    msg = MSG()

    while user32.GetMessageW(ctypes.byref(msg),None, 0,0):
        user32.TranslateMessage(ctypes.byref(msg))
        user32.DispatchMessageW(ctypes.byref(msg))

    user32.UnhookWindowsHookEx(hook)


# TRACK MOUSE MOVEMENT
def trackMouse():
    @LLMP
    def LowLevelMouseProc(nCode, wParam, lParam):
        if nCode == HC_ACTION:
            mouseStruct = ctypes.cast(lParam, ctypes.POINTER(MSLHOOKSTRUCT)).contents
            match wParam:
                case v.WM_LBUTTONDOWN:
                    print(mouseStruct.pt.x, mouseStruct.pt.y)
                case v.WM_RBUTTONDOWN:
                    quitTracking()

        return ctypes.windll.user32.CallNextHookEx(None,nCode, wParam, lParam)
    
    hook = user32.SetWindowsHookExW(
        WH_MOUSE_LL,
        LowLevelMouseProc,
        0,
        0
    )

    if not hook:
        raise ctypes.WinError
    
    msg = MSG()

    while user32.GetMessageW(ctypes.byref(msg),None, 0,0):
        user32.TranslateMessage(ctypes.byref(msg))
        user32.DispatchMessageW(ctypes.byref(msg))

    user32.UnhookWindowsHookEx(hook)


# TRACK BOTH MOUSE AND KEYBOARD
def trackMouseAndKeyboard():
    @LLKP
    def LowLevelKeyboardProc(nCode, wParam, lParam):
        if nCode == HC_ACTION:
            keyboardStruct = ctypes.cast(lParam, ctypes.POINTER(KBDLLHOOKSTRUCT)).contents

            match wParam:
                case v.WM_KEYUP:
                    if keyboardStruct.vkCode >= 60 and keyboardStruct.vkCode <= 90:
                        print(f"pressed: {chr(keyboardStruct.vkCode)}")
                    if chr(keyboardStruct.vkCode) == 'V':
                        quitTracking()

        return ctypes.windll.user32.CallNextHookEx(None, nCode, wParam, lParam)

    @LLMP
    def LowLevelMouseProc(nCode, wparam, lparam):
        if nCode == HC_ACTION:
            mouseStruct = ctypes.cast(lparam, ctypes.POINTER(MSLHOOKSTRUCT)).contents

            match wparam:
                case v.WM_LBUTTONDOWN:
                    print("LEFT ",mouseStruct.pt.x, mouseStruct.pt.y)
                case v.WM_RBUTTONDOWN:
                    print("RIGHT ",mouseStruct.pt.x, mouseStruct.pt.y)

        return ctypes.windll.user32.CallNextHookEx(None,nCode, wparam, lparam)
    
    hook = user32.SetWindowsHookExW(
        WH_MOUSE_LL,
        LowLevelMouseProc,
        0,
        0
    )

    if not hook:
        raise ctypes.WinError
    


    hook2 = user32.SetWindowsHookExW(
        WH_KEYBOARD_LL, 
        LowLevelKeyboardProc,
        0,
        0 #Thread 
    )

    if not hook2:
        raise ctypes.WinError()
    

    msg = MSG()

    while user32.GetMessageW(ctypes.byref(msg),None, 0,0):
        user32.TranslateMessage(ctypes.byref(msg))
        user32.DispatchMessageW(ctypes.byref(msg))

    user32.UnhookWindowsHookEx(hook)
    user32.UnhookWindowsHookEx(hook2)