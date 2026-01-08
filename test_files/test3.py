from depends.dependencies import *

def listen():
    """
    @LLMP is setting up callback for LowLevelMouseProc, with python wrapper class
    Essentially it is: 
        LRESULT CALLBACK LowLevelMouseProc(...)...

    Side notes: CALLBACK is define as: #define CALLBACK _stdcall

    ctypes.cast(obj, type) -> lParam is a memory address of MSLHOOKSTRUCT
    .content is to then see what the location of the memory address contain


    MSLLHOOKSTRUCT* mouseStruct = (MSLLHOOKSTRUCT*)lParam;
    """
    @LLMP
    def LowLevelMouseProc(nCode, wParam, lParam):
        if nCode == HC_ACTION:
            mouseStruct = ctypes.cast(lParam, ctypes.POINTER(MSLHOOKSTRUCT)).contents
            match wParam:
                case v.WM_LBUTTONDOWN: 
                    print(mouseStruct.pt.x, mouseStruct.pt.y)
                # case v.WM_MOUSEMOVE: # uncomment to track movement of mouse
                #     print(mouseStruct.pt.x, mouseStruct.pt.y)
                case v.WM_RBUTTONDOWN:
                    user32.PostQuitMessage(0)
                
        return ctypes.windll.user32.CallNextHookEx(None, nCode, wParam, lParam)
    
    @LLKP
    def LowLevelKeyboardProc(nCode, wParam, lParam):
        if nCode == HC_ACTION:
            keyboardStruct = ctypes.cast(lParam, ctypes.POINTER(KBDLLHOOKSTRUCT)).contents

            match wParam:
                case v.WM_KEYUP:
                    if keyboardStruct.vkCode >= 60 and keyboardStruct.vkCode <= 90:
                        print(f"pressed: {chr(keyboardStruct.vkCode)}")

        return ctypes.windll.user32.CallNextHookEx(None, nCode, wParam, lParam)






    """
    Setup window hooks for any global mouse event, then call the function LowLevelMouseProc in thread 0
    """
    hook = user32.SetWindowsHookExW(
        WH_MOUSE_LL, 
        LowLevelMouseProc,
        0,
        0 #Thread 
    )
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

