from depends.dependencies import *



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

mainhwnd = user32.CreateWindowExW(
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


tabhwnd = user32.CreateWindowExW(
    0,
    WC_TABCONTROL,
    None,
    WS_CHILD | WS_VISIBLE | WS_CLIPSIBLINGS,
    10,10,365, 240,
    mainhwnd,
    None,
    hInstance,
    None
)
def add_tab(index, text):
    item = TCITEM()
    item.mask = TCIF_TEXT
    item.pszText = ctypes.c_wchar_p(text)
    user32.SendMessageW(tabhwnd,TCM_INSERTITEMW, index, ctypes.byref(item))

add_tab(0,"pg1")

msg = MSG()
while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:
    user32.TranslateMessage(ctypes.byref(msg))
    user32.DispatchMessageW(ctypes.byref(msg))


