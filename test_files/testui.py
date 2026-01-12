from ..depends.dependencies import *

@WNDPROC
def WndProc(hwnd, msg, wparam, lparam):
    if msg == WM_DESTROY:
        user32.PostQuitMessage(0)
    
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



msg = MSG()
while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:
    user32.TranslateMessage(ctypes.byref(msg))
    user32.DispatchMessageW(ctypes.byref(msg))