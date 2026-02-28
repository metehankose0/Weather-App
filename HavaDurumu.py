from tkinter import *
from tkinter import messagebox
from PIL import ImageTk,Image
import requests
import io
import os
from dotenv import load_dotenv

# .env dosyasındaki değişkenleri yükle
load_dotenv()

url="https://api.openweathermap.org/data/2.5/weather"
api_key=os.getenv("API_KEY") # API key'i güvenli dosyadan .env'den çekiyoruz
iconUrl="https://openweathermap.org/img/wn/{}@2x.png"

def getWeather(city):
    params={'q':city,'appid':api_key,'lang':"tr",'units':'metric'}
    try:
        response = requests.get(url, params)
        data = response.json()
        
        if data.get("cod") == 200:
            city=data['name'].replace(" Province", "").replace(" province", "").title()
            country=data['sys']['country']
            temp=int(data['main']['temp'])
            icon=data['weather'][0]['icon']
            condition=data['weather'][0]['description']
            return (city,country,temp,icon,condition)
        else:
            return None
    except Exception as e:
        print("Bağlantı hatası:", e)
        return None

def main():
    city=cityEntry.get()
    
    if not city.strip():
        messagebox.showwarning("Uyarı", "Lütfen bir şehir adı giriniz!")
        return

    weather=getWeather(city)

    if weather:
        locationLabel["text"]='{}, {}'.format(weather[0],weather[1])
        tempLabel['text']='{} °C'.format(weather[2])
        conditionLabel['text']=weather[4].capitalize()
        try:
            # 1. Resmi internetten indir
            response = requests.get(iconUrl.format(weather[3]))
            
            # 2. İndirilen veriyi (content) bir dosyaya dönüştür ve aç
            img_data = io.BytesIO(response.content) 
            img = Image.open(img_data)
            
            # 3. Tkinter'ın anlayacağı formata çevir
            icon = ImageTk.PhotoImage(img)
            
            # 4. Ekrana bas ve hafızada tut
            iconLabel.configure(image=icon)
            iconLabel.image = icon 
            
        except Exception as e:
            print("Resim yüklenirken bir sorun oluştu:", e)
    else:
        messagebox.showerror("Hata", "Şehir bulanamadı veya internet bağlantısı yok.")
        # Hata durumunda ekrandaki eski verileri temizle
        locationLabel["text"]=""
        tempLabel['text']=""
        conditionLabel['text']=""
        iconLabel.configure(image='')
        iconLabel.image = None


app=Tk()

app.geometry("350x550")
app.title("🌤️ HAVA DURUMU")
app.configure(bg="#2c3e50") # Koyu lacivert/gri arka plan
app.resizable(False, False) # Boyut sınırlandırması

# Klavyeden Enter tuşuna basıldığında direkt arama yapsın
app.bind('<Return>', lambda event: main())

# Arama Kutusu (Modernleştirilmiş)
cityEntry=Entry(app,justify="center",font=("Helvetica",16,"bold"),bg="#ecf0f1",fg="#2c3e50",borderwidth=0)
cityEntry.pack(fill=BOTH,ipady=15,padx=25,pady=(30, 15))
cityEntry.focus()

def fix_turkish_chars(event):
    char_map = {'þ': 'ş', 'Þ': 'Ş', 'ð': 'ğ', 'Ð': 'Ğ', 'ý': 'ı', 'Ý': 'İ'}
    if event.char in char_map:
        event.widget.insert(INSERT, char_map[event.char])
        return 'break'

cityEntry.bind('<KeyPress>', fix_turkish_chars)

# Arama Butonu
searchButton=Button(app,text="Hava Durumunu Bul",font=("Helvetica",14,"bold"),
                    bg="#e74c3c",fg="white",activebackground="#c0392b",activeforeground="white",
                    borderwidth=0,cursor="hand2",command=main)
searchButton.pack(fill=BOTH,ipady=12,padx=25,pady=5)

# İkon, Seçilen Şehir vs Bilgiler 
iconLabel=Label(app, bg="#2c3e50")
iconLabel.pack(pady=(15, 0))

locationLabel=Label(app,font=('Helvetica',24,'bold'),bg="#2c3e50",fg="white")
locationLabel.pack(pady=(5, 0))

tempLabel=Label(app,font=("Helvetica",45,"bold"),bg="#2c3e50",fg="#f1c40f") 
tempLabel.pack(pady=5)

conditionLabel=Label(app,font=("Helvetica",16),bg="#2c3e50",fg="#bdc3c7")
conditionLabel.pack()

app.mainloop()


