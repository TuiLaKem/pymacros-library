from depends.dependencies import *



@WNDPROC
def WndProc(hwnd, msg, wparam, lparam):

    
    if msg == WM_DESTROY:
        user32.PostQuitMessage(0)
    if msg == WM_NOTIFY:
        # print("asd")
        nhmdr = ctypes.cast(lparam,POINTER(NMHDR)).contents
        
        if nhmdr.code == TCN_SELCHANGE:
            
            index = user32.SendMessageW(tabhwnd, TCM_GETCURSEL,0,0)
            
            for i,page in enumerate(pg):
                if index == i:
                    # print(i, "Shwo")
                    user32.ShowWindow(page, SW_SHOW)
                else:
                    # print(i, "Hide")
                    user32.ShowWindow(page, SW_HIDE)
                # user32.InvalidateRect(page, None, True)
                # user32.UpdateWindow(page)   

        if msg == WM_COMMAND:
            print("as")

                
            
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
pg = []
for i in range(3):
    if i ==0:
        name = "pg" + str(i)
        pgHwnd = user32.CreateWindowExW(
            0,
            "STATIC",
            name,
            WS_CHILD | WS_VISIBLE,
            0,25,365, 240,
            mainhwnd,
            None,
            hInstance,
            None
        )
        button2 = user32.CreateWindowExW(
            0,
            "Button",
            "Stop",
            WS_TABSTOP | WS_VISIBLE | WS_CHILD | BS_DEFPUSHBUTTON,
            145,150,75,50,
            pgHwnd,
            0,
            user32.GetWindowLongPtrW(tabhwnd, GWLP_HINSTANCE),
            None
        )
        pg.append(pgHwnd)
    if i ==1:
        name = "pg" + str(i)
        pgHwnd = user32.CreateWindowExW(
            0,
            "STATIC",
            name,
            WS_CHILD | WS_VISIBLE |SS_NOTIFY,
            0,25,365, 240,
            tabhwnd,
            None,
            hInstance,
            None
        )
        button2 = user32.CreateWindowExW(
            0,
            "Button",
            "Runp",
            WS_TABSTOP | WS_VISIBLE | WS_CHILD | BS_DEFPUSHBUTTON,
            145,150,75,50,
            pgHwnd, # Make sure this is page handle and not the tab control else the button wont update until hovers
            0,
            user32.GetWindowLongPtrW(tabhwnd, GWLP_HINSTANCE),
            None
        )
        pg.append(pgHwnd)

# def add_tab(index, text):
#     item = TCITEM()
#     item.mask = TCIF_TEXT
#     item.pszText = ctypes.c_wchar_p(text)
#     user32.SendMessageW(tabhwnd,TCM_INSERTITEMW, index, ctypes.byref(item))

# add_tab(0,"Record")
# add_tab(1,"Run")



msg = MSG()
while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) != 0:
    user32.TranslateMessage(ctypes.byref(msg))
    user32.DispatchMessageW(ctypes.byref(msg))


