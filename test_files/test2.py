import ctypes
from depends.values import *
from ctypes import wintypes, WINFUNCTYPE, Structure, c_int
from ctypes.wintypes import HWND,HINSTANCE,UINT,HICON,MSG,HANDLE,HBRUSH,LPCWSTR
import sys 
user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32



# -------------------------------
# Constants
# -------------------------------
WS_OVERLAPPEDWINDOW = 0x00CF0000
WS_VISIBLE = 0x10000000
CW_USEDEFAULT = -2147483648
WM_DESTROY = 0x0002

# -------------------------------
# WNDPROC signature
# LRESULT CALLBACK WndProc(HWND, UINT, WPARAM, LPARAM)
# -------------------------------
user32 = ctypes.windll.user32

WPARAM = ctypes.c_uint64
LPARAM = ctypes.c_int64
LRESULT = LPARAM

user32.DefWindowProcW.argtypes = [wintypes.HWND, wintypes.UINT, WPARAM, LPARAM]
user32.DefWindowProcW.restype = LRESULT




HCURSOR = HANDLE
WNDPROC = ctypes.WINFUNCTYPE(
    LRESULT,
    HWND,
    UINT,
    WPARAM,
    LPARAM
)

@WNDPROC
def WindowProc(hwnd, msg, wparam, lparam):
    if msg == WM_DESTROY:
        user32.PostQuitMessage(0)
        return 0
    return user32.DefWindowProcW(hwnd, msg, wparam, lparam)

# -------------------------------
# WNDCLASS structure
# -------------------------------
class WNDCLASS(ctypes.Structure):
    _fields_ = [
        ("style", UINT),
        ("lpfnWndProc", WNDPROC),
        ("cbClsExtra", ctypes.c_int),
        ("cbWndExtra", ctypes.c_int),
        ("hInstance", HINSTANCE),
        ("hIcon", HICON),
        ("hCursor", HCURSOR),
        ("hbrBackground", HBRUSH),
        ("lpszMenuName", LPCWSTR),
        ("lpszClassName", LPCWSTR),
    ]

hInstance = kernel32.GetModuleHandleW(None)
className = "MyWindowClass"

wndclass = WNDCLASS()
wndclass.lpfnWndProc = WindowProc
wndclass.hInstance = hInstance
wndclass.lpszClassName = className

user32.RegisterClassW(ctypes.byref(wndclass))

# -------------------------------
# Create the window
# -------------------------------
hwnd = user32.CreateWindowExW(
    0,
    className,
    "WINFUNCTYPE Example",
    WS_OVERLAPPEDWINDOW | WS_VISIBLE,
    CW_USEDEFAULT,
    CW_USEDEFAULT,
    800,
    600,
    None,
    None,
    hInstance,
    None
)

# button = user32.CreateWindow(
#     "Button",
#     "Click Me!",
#     WS_TABSTOP | WS_VISIBLE | WS_CHILD | BS_BITMAP
# )

# -------------------------------
# Message loop
# -------------------------------
msg = MSG()
while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:
    user32.TranslateMessage(ctypes.byref(msg))
    user32.DispatchMessageW(ctypes.byref(msg))