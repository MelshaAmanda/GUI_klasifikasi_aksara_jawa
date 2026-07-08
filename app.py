import os
import numpy as np
import tensorflow as tf
from PIL import Image
import customtkinter as ctk
from tkinter import filedialog

# ==========================================================
# KONFIGURASI AWAL
# ==========================================================
IMG_SIZE = (224, 224)
MODEL_PATH = "model.h5"
TXT_PATH = "class_names.txt"  # File daftar kelas Anda

# Fungsi untuk membaca class_names.txt 
def load_class_names(txt_path):
    if os.path.exists(txt_path):
        with open(txt_path, "r", encoding="utf-8") as f:  
            # Membaca per baris, menghapus spasi/enter kosong
            classes = [line.strip() for line in f.readlines() if line.strip()]
        print(f"Berhasil memuat {len(classes)} kelas dari {txt_path}")
        return classes
    else:
        print(f"Peringatan: File {txt_path} tidak ditemukan!")
        return []

# memuat daftar kelas
CLASS_NAMES = load_class_names(TXT_PATH)

# tema GUI
ctk.set_appearance_mode("System")  
ctk.set_default_color_theme("blue") 

class ImageClassifierApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Aplikasi Klasifikasi Aksara Jawa")
        self.geometry("500x620")
        self.resizable(False, False)
        
        # Load Model Keras
        self.model = None
        self.load_keras_model()
        
        self.image_path = None
        self.setup_ui()
        
    def load_keras_model(self):
        if os.path.exists(MODEL_PATH):
            try:
                self.model = tf.keras.models.load_model(MODEL_PATH)
                print("Model berhasil dimuat.")
            except Exception as e:
                print(f"Gagal memuat model: {e}")
        else:
            print(f"File {MODEL_PATH} tidak ditemukan di direktori aktif!")

    def setup_ui(self):
        # Judul Aplikasi
        self.title_label = ctk.CTkLabel(self, text="Sistem Pengenalan Aksara Jawa", font=ctk.CTkFont(size=20, weight="bold"))
        self.title_label.pack(pady=20)
        
        # Frame untuk menampilkan gambar
        self.image_frame = ctk.CTkFrame(self, width=250, height=250)
        self.image_frame.pack(pady=10)
        self.image_frame.pack_propagate(False)
        
        self.img_label = ctk.CTkLabel(self.image_frame, text="Belum Ada Gambar\nSilakan Load Data")
        self.img_label.pack(expand=True)
        
        # Tombol Load Data
        self.btn_load = ctk.CTkButton(self, text="📂 Load Gambar / Input", command=self.load_image)
        self.btn_load.pack(pady=15)
        
        # Tombol Klasifikasi
        self.btn_classify = ctk.CTkButton(self, text="🚀 Klasifikasi", command=self.classify_image, fg_color="#ff007f", hover_color="#c70062")
        self.btn_classify.pack(pady=10)
        self.btn_classify.configure(state="disabled") 
        
        # Label Hasil Output
        self.result_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.result_frame.pack(pady=20, fill="x", padx=40)
        
        self.lbl_prediction = ctk.CTkLabel(self.result_frame, text="Prediksi: -", font=ctk.CTkFont(size=18, weight="bold"))
        self.lbl_prediction.pack(anchor="w")
        
        self.lbl_confidence = ctk.CTkLabel(self.result_frame, text="Confidence: -", font=ctk.CTkFont(size=14))
        self.lbl_confidence.pack(anchor="w")

    def load_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
        )
        
        if file_path:
            self.image_path = file_path
            img = Image.open(file_path)
            img_display = ctk.CTkImage(light_image=img, dark_image=img, size=(230, 230))
            
            self.img_label.configure(image=img_display, text="")
            self.img_label.image = img_display
            
            self.btn_classify.configure(state="normal")
            self.lbl_prediction.configure(text="Prediksi: -")
            self.lbl_confidence.configure(text="Confidence: -")

    def classify_image(self):
        if self.model is None:
            self.lbl_prediction.configure(text="Error: Model tidak ditemukan!")
            return
            
        if not CLASS_NAMES:
            self.lbl_prediction.configure(text="Error: class_names.txt kosong/tidak ada!")
            return
            
        if self.image_path:
            try:
                # 1. Preprocess Gambar (Membuka dan resize)
                img = Image.open(self.image_path).convert('RGB')
                img = img.resize(IMG_SIZE)
                img_array = np.array(img, dtype=np.float32)
                
                # ==========================================================
                # (PREPROCESSING MOBILENETV2)
                # ==========================================================
                img_array = (img_array / 127.5) - 1.0
                # ==========================================================
                
                #(1, 224, 224, 3)
                img_array = np.expand_dims(img_array, axis=0)
                
                # 2. Prediksi Model menggunakan data yang sudah di-preprocess
                predictions = self.model.predict(img_array, verbose=0)
                best_idx = np.argmax(predictions[0])
                confidence = predictions[0][best_idx]
                
                if confidence <= 1.0:
                    confidence = confidence * 100
                
                # 3. Tampilkan Nama Kelas
                if best_idx < len(CLASS_NAMES):
                    predicted_class = CLASS_NAMES[best_idx]
                else:
                    predicted_class = f"Indeks {best_idx} (Melebihi baris TXT)"
                    
                self.lbl_prediction.configure(text=f"Prediksi: {predicted_class}")
                self.lbl_confidence.configure(text=f"Confidence: {confidence:.2f}%")
                
            except Exception as e:
                self.lbl_prediction.configure(text="Error saat klasifikasi")
                self.lbl_confidence.configure(text=f"{str(e)}")

if __name__ == "__main__":
    app = ImageClassifierApp()
    app.mainloop()