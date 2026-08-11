import tkinter as tk
from tkinter import messagebox  # 必须引入弹窗模块

# 1. 创建窗口
root = tk.Tk()
root.title("Unicode X")

# 2. 设置图标
root.iconbitmap("image.ico") 

# 3. 输入框上方的标题
label = tk.Label(root, text="请输入需要编解码的文字：", font=("楷体", 15))
label.pack(pady=10)

# 4. 输入框（文字居中）
entry = tk.Entry(root, font=("楷体", 15), justify="center")
entry.pack(pady=10)

# 5. 核心功能：智能处理函数
def do_process():
    input_text = entry.get().strip()
    
    if not input_text:
        result_label.config(text="请先输入文字或编码哦！")
        return
    
    # 智能判断：如果包含 U+ 或 u+，则执行解码
    if "U+" in input_text.upper():
        try:
            codes = input_text.split()
            decoded_chars = []
            for code in codes:
                if code.upper().startswith("U+"):
                    hex_num = code[2:]
                    decoded_chars.append(chr(int(hex_num, 16)))
                else:
                    decoded_chars.append("?")
            result = "".join(decoded_chars)
            result_label.config(text=result)
        except Exception:
            result_label.config(text="解码失败，请检查格式！")
            
    # 否则，默认执行编码
    else:
        unicode_text = " ".join(f"U+{ord(char):04X}" for char in input_text)
        result_label.config(text=unicode_text)

# 6. 核心功能：复制文本函数（强制弹窗版，不管有没有字都会弹！）
def do_copy():
    text_to_copy = result_label.cget("text")  # 获取结果框里的文字
    root.clipboard_clear()  # 清空剪贴板
    root.clipboard_append(text_to_copy)  # 把文字放进剪贴板
    messagebox.showinfo("提示", "复制成功！")  # 强制弹窗

# 7. 开始处理按钮
btn = tk.Button(root, text="开始处理", font=("楷体", 15), command=do_process)
btn.pack(pady=10)

# 8. 结果展示框（使用 Label 实现完美居中）
result_label = tk.Label(
    root, 
    text="", 
    font=("楷体", 15), 
    justify="center",      # 让多行文字内部居中
    anchor="center",       # 让文字在标签框内居中
    wraplength=400,        # 超过400像素自动换行
    width=50,              # 设置一个固定的宽度
    relief="groove",       # 加个边框，看起来像个框
    padx=10, pady=10       # 增加一点内边距
)
result_label.pack(pady=10)

# 9. 复制文本按钮
btn_copy = tk.Button(root, text="复制文本", font=("楷体", 15), command=do_copy)
btn_copy.pack(pady=10)

# 10. 让窗口一直显示
root.mainloop()