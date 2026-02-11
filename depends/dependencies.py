import ctypes
from depends.values import *
import depends.values as v
from ctypes import wintypes, WINFUNCTYPE, Structure, c_int, POINTER
from ctypes.wintypes import HWND,HINSTANCE,UINT,HICON,MSG,HANDLE,HBRUSH,LPCWSTR, POINT,DWORD, WORD,LPSTR,LPWSTR,INT

"""
=============================
    USER32 & KERNEL32
=============================
"""
user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32
comctl32 = ctypes.windll.comctl32


"""
=============================
        MISSING TYPES
=============================
"""

WPARAM  = ctypes.c_uint64
LRESULT = ctypes.c_int64 # LPARAM  = ctypes.c_ulonglong
LPARAM = ctypes.c_uint64
ULONG_PTR = ctypes.c_uint64 #typedef unsigned __int3264 ULONG_PTR;
UINT_PTR = ctypes.c_uint64
HCURSOR = wintypes.HANDLE

"""
Specify that it will take in the correct types, ensure no overflow(common issue)
=============================
    OVERFLOW PROTECTION
=============================
"""
user32.CallNextHookEx.argtypes = [wintypes.HHOOK, ctypes.c_int, WPARAM, LPARAM]
user32.CallNextHookEx.restype  = LRESULT
user32.DefWindowProcW.argtypes = [wintypes.HWND, wintypes.UINT, WPARAM, LPARAM]
user32.DefWindowProcW.restype = LRESULT
user32.GetWindowLongPtrW.argtypes = (ctypes.c_void_p, ctypes.c_int)
user32.GetWindowLongPtrW.restype = ctypes.c_void_p
user32.DestroyWindow.argtypes = [wintypes.HWND]
user32.DestroyWindow.restype = wintypes.BOOL

user32.ShowWindow.argtypes = (ctypes.c_void_p, ctypes.c_int)
user32.ShowWindow.restype = ctypes.c_bool

"""
===================================
            Structures
===================================
"""

"""
Make the structure for MSLHOOKSTRUCT, which is defined on microsoft
    - https://learn.microsoft.com/en-us/windows/win32/api/winuser/ns-winuser-msllhookstruct  

ULONG_PTR is not included in wintypes but is defined as: 
    #typedef unsigned __int3264 ULONG_PTR;
Hence can be redefine in code as c_uint64 
"""
class MSLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [
        ("pt", POINT),
        ("mouseData", DWORD),
        ("flags", DWORD),
        ("time", DWORD),
        ("dwExtraInfo",ULONG_PTR)
    ]

class KBDLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [
        ("vkCode"  , DWORD),
        ("scanCode", DWORD),
        ("flags"   , DWORD),
        ("time"    , DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]



WNDPROC = ctypes.WINFUNCTYPE(
    LRESULT,
    HWND,
    UINT,
    WPARAM,
    LPARAM
)

OnNotify = ctypes.WINFUNCTYPE(
    LRESULT,
    HWND,
    HWND,
    LPARAM,

)

"""
Structure for stuff that utilize wndclass such as registering window before createwindowexw
=============================
    WNDCLASS STRUCTURE
=============================
"""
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

"""
Define the structure of LowLevelMouseProc
"""
LLMP = ctypes.WINFUNCTYPE(
    LRESULT,
    c_int,
    WPARAM,
    LPARAM
)
"""
Define the structure of LowLevelKeyBoardProc
"""
LLKP = ctypes.WINFUNCTYPE(
    LRESULT,
    c_int,
    WPARAM,
    LPARAM
)

class INITCOMMONCONTROLEX(ctypes.Structure):
    _fields_ = [
        ("dwSize", DWORD),
        ("dwICC", DWORD)
    ]
icc = INITCOMMONCONTROLEX(ctypes.sizeof(INITCOMMONCONTROLEX), 
                           ICC_TAB_CLASSES)
comctl32.InitCommonControlsEx(ctypes.byref(icc))

class TCITEM(ctypes.Structure):
    _fields_ = [
        ("mask",        UINT),
        ("dwState",     DWORD),
        ("dwStateMask", DWORD),
        ("pszText",     LPWSTR),
        ("cchTextMax",  c_int),
        ("iItem",       c_int),
        ("lParam",      LPARAM)
    ]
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

class NMHDR(ctypes.Structure):
    _fields_ = [
        ("hwndFrom", HWND),
        ("idFrom", UINT_PTR),
        ("code", INT) # Normally Uint but notify usually gives negative
    ]


def LOWORD(x):
    return x & 0xFFFF

