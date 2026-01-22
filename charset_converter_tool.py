# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import chardet
import os
from datetime import datetime
import threading


class CharsetConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("字符编码转换工具")
        self.root.geometry("900x700")
        self.root.configure(bg="#f5f5f5")
        
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure("TFrame", background="#f5f5f5")
        self.style.configure("TLabel", background="#f5f5f5", font=("Microsoft YaHei", 10))
        self.style.configure("TButton", font=("Microsoft YaHei", 10), padding=8)
        self.style.configure("TLabelframe", background="#f5f5f5", foreground="#2c3e50")
        self.style.configure("TLabelframe.Label", background="#f5f5f5", foreground="#2c3e50", font=("Microsoft YaHei", 10, "bold"))
        self.style.configure("Header.TLabel", font=("Microsoft YaHei", 18, "bold"), foreground="#2c3e50", background="#f5f5f5")
        
        self.selected_files = []
        self.output_dir = ""
        
        self.create_widgets()
    
    def get_all_encodings(self):
        return [
            "utf-8", "utf-8-sig",
            "utf-16", "utf-16-le", "utf-16-be",
            "utf-32", "utf-32-le", "utf-32-be",
            "ascii",
            "big5",
            "cp037", "cp424", "cp437", "cp500", "cp720", "cp737", "cp775",
            "cp850", "cp852", "cp855", "cp856", "cp857", "cp858", "cp860",
            "cp861", "cp862", "cp863", "cp864", "cp865", "cp866", "cp874",
            "cp875", "cp932", "cp949",
            "euc-jp", "euc-kr", "euc-cn", "euc-tw",
            "gb18030", "gbk", "gb2312",
            "hz-gb-2312",
            "iso-2022-jp", "iso-2022-kr", "iso-2022-cn",
            "iso-8859-1", "iso-8859-2", "iso-8859-3", "iso-8859-4",
            "iso-8859-5", "iso-8859-6", "iso-8859-7", "iso-8859-8",
            "iso-8859-9", "iso-8859-10", "iso-8859-11", "iso-8859-13",
            "iso-8859-14", "iso-8859-15", "iso-8859-16",
            "johab",
            "koi8-r", "koi8-u", "koi8-t",
            "kz1048",
            "mac-cyrillic", "mac-greek", "mac-iceland", "mac-latin2",
            "mac-roman", "mac-turkish",
            "ptcp154",
            "shift_jis", "shift-jis", "shift_jis_2004", "shift_jisx0213",
            "tis-620",
            "windows-1250", "windows-1251", "windows-1252", "windows-1253",
            "windows-1254", "windows-1255", "windows-1256", "windows-1257",
            "windows-1258",
            "latin-1", "latin-2", "latin-3", "latin-4", "latin-5",
            "latin-6", "latin-7", "latin-8", "latin-9", "latin-10"
        ]
    
    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        title_label = ttk.Label(main_frame, text="字符编码转换工具", style="Header.TLabel")
        title_label.pack(pady=(0, 20))
        
        file_selection_frame = ttk.LabelFrame(main_frame, text="文件选择", padding="15")
        file_selection_frame.pack(fill=tk.X, pady=(0, 15))
        
        button_frame = ttk.Frame(file_selection_frame)
        button_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.select_single_btn = ttk.Button(button_frame, text="选择单个文件", command=self.select_single_file)
        self.select_single_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.select_multiple_btn = ttk.Button(button_frame, text="选择多个文件", command=self.select_multiple_files)
        self.select_multiple_btn.pack(side=tk.LEFT)
        
        self.clear_btn = ttk.Button(button_frame, text="清空列表", command=self.clear_files)
        self.clear_btn.pack(side=tk.RIGHT)
        
        self.file_listbox = tk.Listbox(file_selection_frame, height=8, font=("Microsoft YaHei", 9))
        self.file_listbox.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = ttk.Scrollbar(file_selection_frame, orient=tk.VERTICAL, command=self.file_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.file_listbox.config(yscrollcommand=scrollbar.set)
        
        encoding_frame = ttk.LabelFrame(main_frame, text="编码设置", padding="15")
        encoding_frame.pack(fill=tk.X, pady=(0, 15))
        
        grid_frame = ttk.Frame(encoding_frame)
        grid_frame.pack(fill=tk.X)
        
        ttk.Label(grid_frame, text="目标编码:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10), pady=5)
        
        self.target_encoding = ttk.Combobox(grid_frame, values=self.get_all_encodings(), state="readonly", width=25)
        self.target_encoding.set("utf-8")
        self.target_encoding.grid(row=0, column=1, sticky=tk.W, pady=5)
        
        self.search_btn = ttk.Button(grid_frame, text="搜索", command=self.search_encoding)
        self.search_btn.grid(row=0, column=2, padx=(10, 0), pady=5)
        
        ttk.Label(grid_frame, text="输出目录:").grid(row=1, column=0, sticky=tk.W, padx=(0, 10), pady=5)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        default_output_dir = f"CharsetConv_{timestamp}"
        self.output_dir_label = ttk.Label(grid_frame, text=default_output_dir, foreground="#7f8c8d")
        self.output_dir_label.grid(row=1, column=1, sticky=tk.W, pady=5)
        
        self.custom_output_btn = ttk.Button(grid_frame, text="自定义目录", command=self.select_output_dir)
        self.custom_output_btn.grid(row=1, column=2, padx=(10, 0), pady=5)
        
        action_frame = ttk.Frame(main_frame)
        action_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.convert_btn = ttk.Button(action_frame, text="开始转换", command=self.start_conversion)
        self.convert_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.progress = ttk.Progressbar(main_frame, mode="determinate")
        self.progress.pack(fill=tk.X, pady=(0, 15))
        
        log_frame = ttk.LabelFrame(main_frame, text="转换日志", padding="15")
        log_frame.pack(fill=tk.BOTH, expand=True)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=10, font=("Consolas", 9))
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        self.log_text.tag_config("info", foreground="#3498db")
        self.log_text.tag_config("success", foreground="#27ae60")
        self.log_text.tag_config("error", foreground="#e74c3c")
        self.log_text.tag_config("warning", foreground="#f39c12")
    
    def log(self, message, tag="info"):
        self.log_text.insert(tk.END, message + "\n", tag)
        self.log_text.see(tk.END)
        self.log_text.update()
    
    def search_encoding(self):
        search_window = tk.Toplevel(self.root)
        search_window.title("搜索编码")
        search_window.geometry("400x300")
        search_window.configure(bg="#f5f5f5")
        
        search_label = ttk.Label(search_window, text="搜索编码:", background="#f5f5f5")
        search_label.pack(pady=10)
        
        search_entry = ttk.Entry(search_window, width=30)
        search_entry.pack(pady=5)
        
        result_listbox = tk.Listbox(search_window, height=10, font=("Microsoft YaHei", 9))
        result_listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        all_encodings = self.get_all_encodings()
        
        def on_search():
            search_term = search_entry.get().lower()
            result_listbox.delete(0, tk.END)
            for encoding in all_encodings:
                if search_term in encoding.lower():
                    result_listbox.insert(tk.END, encoding)
        
        def on_select(event):
            selection = result_listbox.curselection()
            if selection:
                selected_encoding = result_listbox.get(selection[0])
                self.target_encoding.set(selected_encoding)
                search_window.destroy()
        
        search_btn = ttk.Button(search_window, text="搜索", command=on_search)
        search_btn.pack(pady=5)
        
        result_listbox.bind('<<ListboxSelect>>', on_select)
        
        search_entry.bind('<Return>', lambda e: on_search())
        search_entry.focus()
    
    def select_single_file(self):
        file_path = filedialog.askopenfilename(
            title="选择文件",
            filetypes=[("文本文件", "*.txt"), ("所有文件", "*.*")]
        )
        if file_path:
            self.selected_files = [file_path]
            self.update_file_list()
            self.log(f"已选择文件: {os.path.basename(file_path)}", "info")
    
    def select_multiple_files(self):
        file_paths = filedialog.askopenfilenames(
            title="选择多个文件",
            filetypes=[("文本文件", "*.txt"), ("所有文件", "*.*")]
        )
        if file_paths:
            self.selected_files = list(file_paths)
            self.update_file_list()
            self.log(f"已选择 {len(file_paths)} 个文件", "info")
    
    def clear_files(self):
        self.selected_files = []
        self.update_file_list()
        self.log("已清空文件列表", "warning")
    
    def update_file_list(self):
        self.file_listbox.delete(0, tk.END)
        for i, file_path in enumerate(self.selected_files, 1):
            file_name = os.path.basename(file_path)
            self.file_listbox.insert(tk.END, f"{i:02d}. {file_name}")
    
    def select_output_dir(self):
        dir_path = filedialog.askdirectory(title="选择输出目录")
        if dir_path:
            self.output_dir = dir_path
            self.output_dir_label.config(text=dir_path, foreground="#2c3e50")
            self.log(f"自定义输出目录: {dir_path}", "info")
    
    def detect_encoding(self, file_path):
        try:
            with open(file_path, 'rb') as f:
                raw_data = f.read()
                result = chardet.detect(raw_data)
                return result['encoding'], result['confidence']
        except Exception as e:
            self.log(f"检测编码失败: {str(e)}", "error")
            return None, 0
    
    def convert_file(self, file_path, target_encoding, output_dir):
        try:
            source_encoding, confidence = self.detect_encoding(file_path)
            
            if not source_encoding:
                self.log(f"无法检测文件编码: {os.path.basename(file_path)}", "error")
                return False
            
            self.log(f"检测到编码: {source_encoding} (置信度: {confidence:.2%})", "info")
            
            with open(file_path, 'r', encoding=source_encoding, errors='replace') as f:
                content = f.read()
            
            output_filename = os.path.basename(file_path)
            output_path = os.path.join(output_dir, output_filename)
            
            with open(output_path, 'w', encoding=target_encoding, errors='replace') as f:
                f.write(content)
            
            self.log(f"转换成功: {os.path.basename(file_path)} -> {target_encoding}", "success")
            return True
            
        except Exception as e:
            self.log(f"转换失败: {os.path.basename(file_path)} - {str(e)}", "error")
            return False
    
    def start_conversion(self):
        if not self.selected_files:
            messagebox.showwarning("警告", "请先选择要转换的文件！")
            return
        
        target_encoding = self.target_encoding.get()
        
        if not self.output_dir:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            first_file_dir = os.path.dirname(self.selected_files[0])
            self.output_dir = os.path.join(first_file_dir, f"CharsetConv_{timestamp}")
        
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
            self.log(f"创建输出目录: {self.output_dir}", "info")
        
        self.convert_btn.config(state="disabled")
        self.progress['value'] = 0
        self.progress['maximum'] = len(self.selected_files)
        
        thread = threading.Thread(target=self.convert_files, args=(target_encoding,))
        thread.daemon = True
        thread.start()
    
    def convert_files(self, target_encoding):
        success_count = 0
        fail_count = 0
        
        for i, file_path in enumerate(self.selected_files):
            self.log(f"正在转换 ({i+1}/{len(self.selected_files)}): {os.path.basename(file_path)}", "info")
            
            if self.convert_file(file_path, target_encoding, self.output_dir):
                success_count += 1
            else:
                fail_count += 1
            
            self.progress['value'] = i + 1
            self.root.update()
        
        self.log(f"\n转换完成！成功: {success_count}, 失败: {fail_count}", "success")
        self.log(f"文件已保存到: {self.output_dir}", "success")
        
        self.convert_btn.config(state="normal")
        
        if success_count > 0:
            messagebox.showinfo("完成", f"转换完成！\n成功: {success_count}\n失败: {fail_count}\n\n文件已保存到:\n{self.output_dir}")


def main():
    root = tk.Tk()
    app = CharsetConverter(root)
    root.mainloop()


if __name__ == "__main__":
    main()
