import tkinter as tk

root = tk.Tk()
root.title("Toggle Panel Example")
root.geometry("360x240")

# สร้าง Frame ที่ต้องการซ่อนไว้ก่อน
settings_frame = tk.LabelFrame(root, text="ตั้งค่าเพิ่มเติม", padx=12, pady=12)
tk.Label(settings_frame, text="API Key:").pack(anchor="w")
tk.Entry(settings_frame, width=30).pack(pady=(0, 8))
tk.Checkbutton(settings_frame, text="เปิดโหมดอัตโนมัติ").pack(anchor="w")

is_visible = False

def toggle_settings():
    global is_visible
    if is_visible:
        settings_frame.pack_forget()
        toggle_btn.config(text="แสดงตั้งค่า")
        is_visible = False
    else:
        settings_frame.pack(fill="x", padx=16, pady=8)
        toggle_btn.config(text="ซ่อนตั้งค่า")
        is_visible = True

toggle_btn = tk.Button(root, text="แสดงตั้งค่า", command=toggle_settings)
toggle_btn.pack(pady=16)

root.mainloop()