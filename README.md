Bu proqram müəllimlər və təlimçilər üçün nəzərdə tutulmuş, şagird davamiyyətini rəqəmsallaşdıran interaktiv bir alətdir. Python və Tkinter kitabxanası əsasında hazırlanıb.
Funksiyalar

Fərdiləşdirilmiş QR: QR-kodun rəngini palitradan seçmək imkanı.
Brendinq: QR-kodun mərkəzinə avtomatik loqo (`logo.png`) əlavə edilməsi.
Geniş Format Dəstəyi: Nəticəni həm PNG, həm də PDF formatında saxlama imkanı.
Məlumat Bazası: Yaradılan hər bir QR-kod haqqında məlumatlar avtomatik olaraq `attendance.csv` faylına qeyd edilir.
İstifadəçi Dostu İnterfeys: Tamamilə yenilənmiş və sadələşdirilmiş GUI dizaynı.

 Proyekt Strukturu

```text
├── app.py              # Əsas proqram faylı
├── requirements.txt    # Lazımi kitabxanaların siyahısı
├── README.md           # Layihə haqqında məlumat
├── logo.png            # QR-ın mərkəzinə qoyulacaq loqo (opsional)
├── attendance.csv      # Davamiyyət siyahısı (avtomatik yaranır)
└── output/             # QR-kodların saxlanıldığı qovluq

```

 Quraşdırma

1. Əvvəlcə repozitoriyanı klonlayın və ya faylları yükləyin.
2. Lazımi kitabxanaları terminal vasitəsilə quraşdırın:



1. Dərs adı, Tarix və Şagird adı məlumatlarını daxil edin.
2. "Rəng Seç" düyməsi ilə QR-kodun rəngini təyin edin.
3. "QR-kod Yarat və Saxla" düyməsinə klikləyin.
4. Açılan pəncərədə faylın adını və formatını (PNG/PDF) seçərək yadda saxlayın.

