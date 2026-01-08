import ctypes
from values import *
import values as v
from ctypes import wintypes, WINFUNCTYPE, Structure, c_int, POINTER
from ctypes.wintypes import HWND,HINSTANCE,UINT,HICON,MSG,HANDLE,HBRUSH,LPCWSTR, POINT,DWORD
import sys 


def listen():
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


    # LPARAM  = ctypes.c_ulonglong
    #typedef unsigned __int3264 ULONG_PTR;
    ULONG_PTR = ctypes.c_uint64

    """# Specify that it will take in the correct types, ensure no overflow(common issue)"""
    user32.CallNextHookEx.argtypes = [wintypes.HHOOK, ctypes.c_int, WPARAM, LPARAM]
    user32.CallNextHookEx.restype  = LRESULT
    HCURSOR = HANDLE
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

    """
    Define the structure of LowLevelMouseProc
    """
    LLMP = ctypes.WINFUNCTYPE(
        LRESULT,
        c_int,
        WPARAM,
        LPARAM
    )

    LLKP = ctypes.WINFUNCTYPE(
        LRESULT,
        c_int,
        WPARAM,
        LPARAM
    )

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

