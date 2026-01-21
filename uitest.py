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
            print("recording")

            pymacros.trackMouseAndKeyboard()
            
        if wparam == STOP_BTN:
            print("stop")

            pymacros.quitTracking()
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
    WS_OVERLAPPEDWINDOW | WS_VISIBLE,
    0,0,400,400,
    None,
    None,
    hInstance,
    None
)

button = user32.CreateWindowExW(
    0,
    "Button",
    "Record",
    WS_TABSTOP | WS_VISIBLE | WS_CHILD | BS_DEFPUSHBUTTON,
    100,100,100,100,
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
    200,100,100,100,
    hwnd,
    STOP_BTN,
    user32.GetWindowLongPtrW(hwnd, GWLP_HINSTANCE),
    None
)

msg = MSG()
while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:
    user32.TranslateMessage(ctypes.byref(msg))
    user32.DispatchMessageW(ctypes.byref(msg))