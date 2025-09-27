import os
import sys
import tkinter as tk
from tkinter import ttk
from openai import OpenAI

# --- FIX lỗi Tkinter không tìm thấy init.tcl ---
# Đoạn mã này giúp Tkinter tìm đúng các file tcl/tk cần thiết,
# đặc biệt hữu ích khi chạy Python từ một môi trường không chuẩn hoặc ảo.
base_dir = sys.base_prefix  # Đường dẫn gốc của cài đặt Python
tcl_dir = os.path.join(base_dir, "tcl", "tcl8.6")
tk_dir = os.path.join(base_dir, "tcl", "tk8.6")

os.environ["TCL_LIBRARY"] = tcl_dir
os.environ["TK_LIBRARY"] = tk_dir


# ------------------------------------------------


class TextTranslatorApp:
    def __init__(self, root):
        self.root = root
        root.title("Text Translator (OpenAI)")

        # KẾT NỐI OPENAI VỚI KHÓA API CỦA BẠN ĐÃ ĐƯỢC THAY THẾ
        # KHÓA API CỦA BẠN: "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"
        self.client = OpenAI(
            api_key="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")

        self.create_widgets()

    def create_widgets(self):
        # Tạo và định vị các widget (phần tử giao diện)

        # Nhãn và ô nhập văn bản cần dịch
        label1 = tk.Label(self.root, text="Enter text to translate:")
        self.entry = tk.Entry(self.root, width=50)

        # Nhãn và Combobox chọn ngôn ngữ nguồn
        label2 = tk.Label(self.root, text="Choose source language:")
        self.source_lang = ttk.Combobox(
            self.root,
            values=["English", "Spanish", "French", "Vietnamese", "Japanese", "Chinese"],
            state="readonly"  # Không cho phép gõ vào, chỉ chọn từ danh sách
        )
        self.source_lang.set("English")  # Giá trị mặc định

        # Nhãn và Combobox chọn ngôn ngữ đích
        label3 = tk.Label(self.root, text="Choose target language:")
        self.target_lang = ttk.Combobox(
            self.root,
            values=["English", "Spanish", "French", "Vietnamese", "Japanese", "Chinese"],
            state="readonly"  # Không cho phép gõ vào, chỉ chọn từ danh sách
        )
        self.target_lang.set("Vietnamese")  # Giá trị mặc định

        # Nút Dịch
        translate_button = tk.Button(self.root, text="Translate", command=self.translate_text)

        # Nhãn hiển thị kết quả dịch
        self.result_label = tk.Label(self.root, text="Translated text will appear here.",
                                     wraplength=400, justify="left", anchor="nw")  # Căn lề trái, trên

        # Đặt layout sử dụng Grid
        # padx, pady để tạo khoảng trống xung quanh các widget
        label1.grid(row=0, column=0, padx=10, pady=10, sticky="w")  # Sticky "w" để căn trái
        self.entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")  # Sticky "ew" để lấp đầy theo chiều ngang
        label2.grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.source_lang.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
        label3.grid(row=2, column=0, padx=10, pady=10, sticky="w")
        self.target_lang.grid(row=2, column=1, padx=10, pady=10, sticky="ew")
        translate_button.grid(row=3, column=0, columnspan=2, pady=10)  # Chiếm 2 cột
        self.result_label.grid(row=4, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")  # Lấp đầy mọi hướng

        # Cấu hình để cột 1 có thể mở rộng khi cửa sổ thay đổi kích thước
        self.root.grid_columnconfigure(1, weight=1)
        # Cấu hình để hàng 4 có thể mở rộng
        self.root.grid_rowconfigure(4, weight=1)

    def translate_text(self):
        text_to_translate = self.entry.get()
        source = self.source_lang.get()
        target = self.target_lang.get()

        # Kiểm tra nếu ô nhập liệu trống
        if not text_to_translate.strip():
            self.result_label.config(text="Vui lòng nhập văn bản để dịch.")
            return

        prompt = f"Translate the following text from {source} to {target}:\n\n{text_to_translate}"
        self.result_label.config(text="Đang dịch...")  # Thông báo cho người dùng biết đang xử lý

        try:
            # Gọi API của OpenAI để dịch văn bản
            completion = self.client.chat.completions.create(
                model="gpt-4o-mini",  # Sử dụng model GPT-4o Mini
                messages=[
                    {"role": "system",
                     "content": "You are a translation assistant. Translate accurately and naturally."},
                    {"role": "user", "content": prompt}
                ]
            )
            translated_text = completion.choices[0].message.content
            self.result_label.config(text=translated_text)
        except Exception as e:
            # Xử lý các lỗi có thể xảy ra khi gọi API
            translated_text = f"Lỗi khi gọi API: {e}\nVui lòng kiểm tra kết nối internet hoặc khóa API của bạn."
            self.result_label.config(text=translated_text, fg="red")  # Hiển thị lỗi màu đỏ


if __name__ == "__main__":
    root = tk.Tk()
    app = TextTranslatorApp(root)
    root.mainloop()