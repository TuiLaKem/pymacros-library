from depends.dependencies import *
import pymacros

RECORD_BTN = 100
STOP_BTN = 200



@WNDPROC
def WndProc(hwnd, msg, wparam, lparam):
    if msg == WM_DESTROY:
        user32.PostQuitMessage(0)
    if msg == WM_COMMAND:
        if wparam == RECORD_BTN:
            user32.ShowWindow(button2, SW_SHOW)
            hideWin(button)
            
            pymacros.clearList()
            pymacros.trackMouseAndKeyboard()
            
        if wparam == STOP_BTN:
            
            user32.ShowWindow(button, SW_SHOW)
            pymacros.quitTracking()
            hideWin(button2)
            if pymacros.actionsList:
                for item in pymacros.actionsList:
                    item.printItem()

            
    return user32.DefWindowProcW(hwnd, msg, wparam,lparam)

hInstance = kernel32.GetModuleHandleW(None)
className = "Test"

wndClass = WNDCLASS()
wndClass.lpfnWndProc = WndProc
wndClass.hInstance = hInstance
wndClass.lpszClassName = className

user32.RegisterClassW(ctypes.byref(wndClass))

hwnd = user32.CreateWindowExW(
    0,
    className,
    "Testing",
    WS_OVERLAPPED | WS_CAPTION | WS_SYSMENU | WS_MINIMIZEBOX | WS_VISIBLE ,
    0,0,400,300,
    None,
    None,
    hInstance,
    None
)

button = user32.CreateWindowExW(
    0,
    "Button",
    "Record",
    WS_TABSTOP | WS_VISIBLE | WS_CHILD | BS_DEFPUSHBUTTON ,
    145,100,75,50,
    hwnd,
    RECORD_BTN,
    user32.GetWindowLongPtrW(hwnd, GWLP_HINSTANCE),
    None
)


button2 = user32.CreateWindowExW(
    0,
    "Button",
    "Stop",
    WS_TABSTOP | WS_VISIBLE | WS_CHILD | BS_DEFPUSHBUTTON,
    145,150,75,50,
    hwnd,
    STOP_BTN,
    user32.GetWindowLongPtrW(hwnd, GWLP_HINSTANCE),
    None
)
button3 = user32.CreateWindowExW(
    0,
    "Button",
    "Start",
    WS_TABSTOP | WS_VISIBLE | WS_CHILD | BS_DEFPUSHBUTTON,
    0,50,75,50,
    hwnd,
    STOP_BTN,
    user32.GetWindowLongPtrW(hwnd, GWLP_HINSTANCE),
    None
)

def hideWin(btn):
    user32.ShowWindow(btn, SW_HIDE)
    user32.UpdateWindow(hwnd)

msg = MSG()
while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:
    user32.TranslateMessage(ctypes.byref(msg))
    user32.DispatchMessageW(ctypes.byref(msg))