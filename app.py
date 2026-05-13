import qrcode
import csv
import os
from tkinter import *
from tkinter import filedialog, colorchooser, messagebox
from PIL import Image, ImageTk

# QR yaratma funksiyası
def generate_qr():
    lesson = lesson_entry.get()
    date = date_entry.get()
    student = student_entry.get()
    
    if not student or not lesson:
        messagebox.showwarning("Xəta", "Şagird və Dərs adı boş ola bilməz!")
        return

    # QR-kodun içindəki məlumat (Form linki)
    form_link = "https://docs.google.com/forms/d/e/1FAIpQLScBe-K7qdIHzVzsTLUMH3q6X-3QLevBvpxfxGp-SgvzHccTmw/viewform"

    # QR tənzimləmələri
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H, # Loqo üçün yüksək xəta korreksiyası
        box_size=10,
        border=4,
    )
    qr.add_data(form_link)
    qr.make(fit=True)

    # Rəngləri tətbiq et (İstifadəçinin seçdiyi rənglərlə)
    img = qr.make_image(fill_color=qr_color, back_color="white").convert('RGB')

    # Loqo əlavə etmək (Əgər loqo seçilibsə)
    try:
        logo_path = "logo.png" # Proyekt qovluğunda logo.png olmalıdır
        if os.path.exists(logo_path):
            logo = Image.open(logo_path)
            # Loqonun ölçüsünü tənzimlə
            pos = ((img.size[0] - 60) // 2, (img.size[1] - 60) // 2)
            logo = logo.resize((60, 60))
            img.paste(logo, pos)
    except:
        pass

    # Faylı yadda saxlama yeri (İstifadəçi seçir)
    file_path = filedialog.asksaveasfilename(
        initialdir="output",
        initialfile=f"{student}_qr",
        defaultextension=".png",
        filetypes=[("PNG faylı", "*.png"), ("PDF faylı", "*.pdf")]
    )

    if file_path:
        img.save(file_path)
        
        # CSV-yə qeyd
        save_to_csv(student, lesson, date)
        result_label.config(text=f"Yadda saxlanıldı: {os.path.basename(file_path)}")
        messagebox.showinfo("Uğurlu", "QR-kod və məlumatlar yadda saxlanıldı!")

def save_to_csv(student, lesson, date):
    file_exists = os.path.isfile("attendance.csv")
    with open("attendance.csv", "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Şagird", "Dərs", "Tarix"])
        writer.writerow([student, lesson, date])

# Rəng seçimi funksiyası
qr_color = "black"
def choose_color():
    global qr_color
    color = colorchooser.askcolor(title="QR rəngini seçin")
    if color[1]:
        qr_color = color[1]
        color_btn.config(bg=qr_color)

# GUI pəncərəsi
window = Tk()
window.title("QR Attendance System PRO")
window.geometry("400x500")
window.configure(padx=20, pady=20)

# İnterfeys elementləri
Label(window, text="Dərsin adı", font=("Arial", 10, "bold")).pack()
lesson_entry = Entry(window, width=35)
lesson_entry.pack(pady=5)

Label(window, text="Tarix", font=("Arial", 10, "bold")).pack()
date_entry = Entry(window, width=35)
date_entry.insert(0, "13.05.2026") # Avtomatik tarix
date_entry.pack(pady=5)

Label(window, text="Şagird adı", font=("Arial", 10, "bold")).pack()
student_entry = Entry(window, width=35)
student_entry.pack(pady=5)

# Rəng seçmə düyməsi
Label(window, text="QR Rəngi:").pack(pady=5)
color_btn = Button(window, text="Rəng Seç", command=choose_color, width=20)
color_btn.pack()

# QR yarat düyməsi
Button(window, text="QR-kod Yarat və Saxla", command=generate_qr, 
       bg="#4CAF50", fg="white", font=("Arial", 11, "bold"), pady=10).pack(pady=20)

result_label = Label(window, text="", fg="blue")
result_label.pack()

window.mainloop()