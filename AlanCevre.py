import tkinter as tk
import customtkinter as ctk
import math

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

uygulama = ctk.CTk()
uygulama.title("Alan ve Çevre Hesaplama Simülatörü")
uygulama.geometry("600x400")
uygulama.resizable(False, False)  
uygulama.configure(fg_color="#1a1a1a")

solMenu = ctk.CTkFrame(uygulama, width=160, fg_color="#212121", corner_radius=0)
solMenu.pack(side="left", fill="y")
menuBaslik = ctk.CTkLabel(solMenu, text="Şekiller", font=("Arial", 14, "bold"))
menuBaslik.pack(pady=20, padx=15)

ortaAlan = ctk.CTkFrame(uygulama, fg_color="transparent")
ortaAlan.pack(side="left", expand=True, fill="both", padx=20, pady=20)
baslik = ctk.CTkLabel(ortaAlan,text="ALAN VE ÇEVRE HESAPLAMA SİMÜLATÖRÜ",font=("Arial", 16, "bold"),)
baslik.pack(pady=(10, 20))

def karehesaplama():
     for i in ortaAlan.winfo_children():
          i.destroy()

     def hesapla():
          kenar = float(textbox.get())
          alan = kenar * kenar
          cevre = kenar * 4
          sonuc.configure(text=f"Çevre: {cevre} \n Alan: {alan}")

     baslik = ctk.CTkLabel(ortaAlan, text="Kare Hesaplama",font=("Arial",16,"bold"))
     baslik.pack(pady=10)

     textbox = ctk.CTkEntry(ortaAlan, placeholder_text="Kenar uzunluğu",width=220,height=35)
     textbox.pack(pady=10)

     sonuc = ctk.CTkLabel(ortaAlan,text="Sonuç: ",font=("Arial",14),text_color="#10b981")
     sonuc.pack(pady=10)

     hesaplabtn = ctk.CTkButton(ortaAlan,text="Hesapla",command=hesapla,width=150)
     hesaplabtn.pack(pady=10)

def Dikdortgenhesaplama():
     for i in ortaAlan.winfo_children():
          i.destroy()

     def hesapla():
          kenar1 = float(textbox1.get())
          kenar2 = float(textbox2.get())
          alan = kenar1 * kenar2
          cevre = (kenar1*2)+(kenar2*2)
          sonuc.configure(text=f"Çevre: {cevre} \n Alan: {alan}")

     baslik = ctk.CTkLabel(ortaAlan, text="Dikdörtgen Hesaplama",font=("Arial",16,"bold"))
     baslik.pack(pady=10)

     textbox1 = ctk.CTkEntry(ortaAlan, placeholder_text="1.Kenar uzunluğu",width=220,height=35)
     textbox1.pack(pady=10)

     textbox2 = ctk.CTkEntry(ortaAlan, placeholder_text="2.Kenar uzunluğu",width=220,height=35)
     textbox2.pack(pady=10)

     sonuc = ctk.CTkLabel(ortaAlan,text="Sonuç: ",font=("Arial",14),text_color="#10b981")
     sonuc.pack(pady=10)

     hesaplabtn = ctk.CTkButton(ortaAlan,text="Hesapla",command=hesapla,width=150)
     hesaplabtn.pack(pady=10)

def ucgenhesaplama():
     for i in ortaAlan.winfo_children():
          i.destroy()

     def hesapla():
          kenar1 = float(textbox1.get())
          kenar2 = float(textbox2.get())
          kenar3 = float(textbox3.get())

          if(kenar1+kenar2>kenar3) and (kenar1+kenar3>kenar2) and (kenar2+kenar3>kenar1):
               cevre = kenar1+kenar2+kenar3
               u = cevre/2
               alan = math.sqrt(u*(u-kenar1)*(u-kenar2)*(u-kenar3))
               sonuc.configure(text=f"Çevre: {cevre} \n Alan: {alan}")
          else:
               sonuc.configure(text="Böyle bir üçgen var olamaz!")

     baslik = ctk.CTkLabel(ortaAlan, text="Üçgen Hesaplama",font=("Arial",16,"bold"))
     baslik.pack(pady=10)

     textbox1 = ctk.CTkEntry(ortaAlan, placeholder_text="1.Kenar uzunluğu",width=220,height=35)
     textbox1.pack(pady=10)

     textbox2 = ctk.CTkEntry(ortaAlan, placeholder_text="2.Kenar uzunluğu",width=220,height=35)
     textbox2.pack(pady=10)

     textbox3 = ctk.CTkEntry(ortaAlan, placeholder_text="3.Kenar uzunluğu",width=220,height=35)
     textbox3.pack(pady=10)

     sonuc = ctk.CTkLabel(ortaAlan,text="Sonuç: ",font=("Arial",14),text_color="#10b981")
     sonuc.pack(pady=10)

     hesaplabtn = ctk.CTkButton(ortaAlan,text="Hesapla",command=hesapla,width=150)
     hesaplabtn.pack(pady=10)

def dairehesaplama():
     for i in ortaAlan.winfo_children():
          i.destroy()

     def hesapla():
          yaricap = float(textbox.get())
          alan = math.pi*yaricap**2
          cevre = math.pi*yaricap*2
          sonuc.configure(text=f"Çevre: {cevre} \n Alan: {alan}")

     baslik = ctk.CTkLabel(ortaAlan, text="Daire Hesaplama",font=("Arial",16,"bold"))
     baslik.pack(pady=10)

     textbox = ctk.CTkEntry(ortaAlan, placeholder_text="Yarıçap",width=220,height=35)
     textbox.pack(pady=10)

     sonuc = ctk.CTkLabel(ortaAlan,text="Sonuç: ",font=("Arial",14),text_color="#10b981")
     sonuc.pack(pady=10)

     hesaplabtn = ctk.CTkButton(ortaAlan,text="Hesapla",command=hesapla,width=150)
     hesaplabtn.pack(pady=10)


karebuton = ctk.CTkButton(solMenu, text="Kare", width=130, command=karehesaplama)
karebuton.pack(pady=8, padx=15)

dikdorgenbuton = ctk.CTkButton(solMenu, text="Dikdörtgen", width=130,command=Dikdortgenhesaplama)
dikdorgenbuton.pack(pady=8, padx=15)

ucgenbuton = ctk.CTkButton(solMenu, text="Üçgen", width=130,command=ucgenhesaplama)
ucgenbuton.pack(pady=8, padx=15)

dairebuton = ctk.CTkButton(solMenu, text="Daire", width=130,command=dairehesaplama)
dairebuton.pack(pady=8, padx=15)



inputKutusu = ctk.CTkEntry(ortaAlan, placeholder_text="Değer girin...", width=250, height=35)
inputKutusu.pack(pady=10)


uygulama.mainloop()

"""while True:
    
    n=int(input("Alan ve çevre asistanına hoşgeldiniz.Lütfen işlem yapmak istediğiniz objeyi seçin=\n1-KARE\n2-DİKDÖRTGEN\n3-DAİRE\n İşlemi girin:"))
    def kare():
        x=int(input("Kareyle ilgili yapmak istediğiniz işlemi seçiniz: \n 1-ALAN: \n 2-ÇEVRE:"))
        if x==1:
            kenar=int(input("karenin kenarını giriniz lütfen:"))
            alan=kenar*kenar
            print("karenin alanı:",alan)

        if x==2:
            kenar=int(input("karenin kenarını giriniz lütfen:"))
            çevre=kenar*4
            print("Karenin çevresi:",çevre)
    
    def dikdor():
        x=int(input("Dikdörtgenle  ilgili yapmak istediğiniz işlemi seçiniz: \n 1-ALAN: \n 2-ÇEVRE:"))
        if x==1:
                kenar=int(input("Dikdörtgenin uzun kenarını giriniz lütfen:"))
                kısa=int(input("Kısa kenarı giriniz lütfen"))
                alan=kenar*kısa
                if kenar < kısa:
                     print("Üzgünüm yanlış tuşladınız kapatılıyorrrr.")
                    
                else:
                
                 print("Dikdörtgenin alanı:",alan)
                

        if x==2:
            kenar=int(input("Dikdörtgenin uzun kenarını giriniz lütfen:"))
            kısa=int(input("Kısa kenarı giriniz lütfen"))
            çevre=(kenar*2)+(kısa*2)
            if kenar < kısa:
                     print("Üzgünüm yanlış tuşladınız kapatılıyorrrr.")
                     
            else:
             print("Dikdörtgenin alanı:",çevre)
            
            

    def daire() :
         
         dairekenar=int(input("Daire ile yapmak istediğiniz işlemi girin \n 1-Alan\n 2-Çevre: \n Yarıçapı girin"))
         if dairekenar==2:
                yarı=int(input("Dairenin yarıçapını girin lütfen:"))
                alans=2*3*yarı
                print("Darenin çevresi:",alans)
                
         if dairekenar==1:
                yarı=int(input("Dairenin yarıçapını girin lütfen:"))
                dalan=(yarı*yarı)*3
                print("Dairenin alanı:",dalan)
                
        
        


    
    
    
    if (n==1):
         kare()

    if (n==2):
         dikdor()
    
    if (n==3):
         daire()

     


"""