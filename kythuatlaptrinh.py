import tkinter as tk
from tkinter import messagebox

# Thuật toán Merge Sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])
    return merge(left_half, right_half)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Thuật toán Quick Sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    less = [x for x in arr[1:] if x <= pivot]
    greater = [x for x in arr[1:] if x > pivot]
    return quick_sort(less) + [pivot] + quick_sort(greater)

# Hàm thực hiện sắp xếp và hiển thị kết quả
def sort_and_display():
    try:
        arr = list(map(int, entry.get().split(',')))  # Nhập mảng từ người dùng
    except ValueError:
        messagebox.showerror("Lỗi nhập liệu", "Vui lòng nhập mảng số nguyên hợp lệ, các số phải được phân cách bằng dấu phẩy.")
        return

    # Xử lý Merge Sort
    if sort_method.get() == 'Merge Sort':
        result = merge_sort(arr)
        result_label.config(text="Kết quả Merge Sort: " + str(result))
    
    # Xử lý Quick Sort
    elif sort_method.get() == 'Quick Sort':
        result = quick_sort(arr)
        result_label.config(text="Kết quả Quick Sort: " + str(result))

# Tạo giao diện
window = tk.Tk()
window.title("Mô Phỏng Thuật Toán Sắp Xếp")

# Đặt kích thước cửa sổ cụ thể (ví dụ: 800x600)
window.geometry("800x600")
window.config(bg="#f4f4f9")  # Màu nền sáng dễ chịu

# Tạo khung chính
frame = tk.Frame(window, padx=40, pady=40, bg="#f4f4f9")
frame.pack(padx=10, pady=10, fill="both", expand=True)

# Tiêu đề với màu chữ xanh nước biển
title_label = tk.Label(frame, text="Thuật Toán Sắp Xếp", font=("Arial", 40, "bold"), bg="#f4f4f9", fg="#1E90FF")  # Màu xanh nước biển
title_label.pack(pady=20)

# Mảng nhập từ người dùng
label = tk.Label(frame, text="Nhập mảng số, các số cách nhau bằng dấu phẩy:", font=("Arial", 18), bg="#f4f4f9")
label.pack()

entry = tk.Entry(frame, width=60, font=("Arial", 18), bd=2, relief="solid", justify="center")
entry.pack(pady=20)

# Chọn phương pháp sắp xếp
sort_method = tk.StringVar(value="Merge Sort")
merge_sort_radio = tk.Radiobutton(frame, text="Merge Sort", variable=sort_method, value="Merge Sort", font=("Arial", 18), bg="#f4f4f9", activebackground="#f4f4f9")
quick_sort_radio = tk.Radiobutton(frame, text="Quick Sort", variable=sort_method, value="Quick Sort", font=("Arial", 18), bg="#f4f4f9", activebackground="#f4f4f9")
merge_sort_radio.pack()
quick_sort_radio.pack()

# Nút sắp xếp
def on_hover(event):
    sort_button.config(bg="#45a049")  # Màu nền khi hover

def on_leave(event):
    sort_button.config(bg="#4CAF50")  # Màu nền khi không hover

sort_button = tk.Button(frame, text="Sắp Xếp", command=sort_and_display, font=("Arial", 16), bg="#4CAF50", fg="white", relief="raised", padx=25, pady=15)
sort_button.pack(pady=30)

# Sự kiện khi di chuột vào nút
sort_button.bind("<Enter>", on_hover)
sort_button.bind("<Leave>", on_leave)

# Kết quả
result_label = tk.Label(frame, text="Kết quả: ", font=("Arial", 18), bg="#f4f4f9")
result_label.pack(pady=10)

# Chạy giao diện
window.mainloop()