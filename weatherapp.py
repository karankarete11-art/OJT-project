from tkinter import *
from tkinter import ttk, messagebox
import requests 

# Expanded and cleaned city list
cities = sorted(list(set([
    "Anantapur", "Chittoor", "East Godavari", "Ahmedabad", "Amreli", "Bharuch", "Kheda (Nadiad)", 
    "Vadodara", "Valsad", "Surendranagar", "Surat", "Rajkot", "Patan", "Navsari", "Narmada", 
    "Morbi", "Mehsana", "Junagadh", "Jamnagar", "Gir Somnath", "Dahod", "Dang", "Devbhoomi Dwarka", 
    "Gandhinagar", "Botad", "Bhavnagar", "Bilaspur", "Chamba", "Hamirpur", "Kangra", "Kinnaur", 
    "Kullu", "Lahaul and Spiti", "Mandi", "Shimla", "Sirmaur", "Solan", "Una", "Bokaro", "Chatra", 
    "Deoghar", "Dhanbad", "Dumka", "Garhwa", "Giridih", "Godda", "Gumla", "Hazaribagh", "Jamtara", 
    "Khunti", "Koderma", "Latehar", "Lohardaga", "Pakur", "Palamu", "Ramgarh", "Ranchi", "Sahibganj", 
    "Seraikela Kharsawan", "Simdega", "West Singhbhum", "Bagalkot", "Bangalore Rural", "Bangalore Urban", 
    "Belgaum", "Bellary", "Bidar", "Vijayapura", "Chamarajanagar", "Chikmagalur", "Chitradurga", 
    "Dakshina Kannada", "Davanagere", "Dharwad", "Gadag", "Gulbarga", "Hassan", "Haveri", "Kodagu", 
    "Kolar", "Koppal", "Mandya", "Mysore", "Raichur", "Ramanagara", "Shimoga", "Tumkur", "Udupi", 
    "Uttara Kannada", "Yadgir", "Alappuzha", "Ernakulam", "Idukki", "Kannur", "Kasaragod", "Kollam", 
    "Kottayam", "Kozhikode", "Malappuram", "Palakkad", "Pathanamthitta", "Thiruvananthapuram", 
    "Thrissur", "Wayanad", "Agar Malwa", "Alirajpur", "Anuppur", "Ashoknagar", "Balaghat", "Barwani", 
    "Betul", "Bhind", "Bhopal", "Burhanpur", "Chhatarpur", "Chhindwara", "Damoh", "Datia", "Dewas", 
    "Dhar", "Dindori", "Guna", "Gwalior", "Harda", "Hoshangabad", "Indore", "Jabalpur", "Jhabua", 
    "Katni", "Khandwa", "Khargone", "Mandla", "Mandsaur", "Morena", "Narsinghpur", "Neemuch", 
    "Panna", "Raisen", "Rajgarh", "Ratlam", "Rewa", "Sagar", "Satna", "Sehore", "Seoni", "Kota", 
    "Sikar", "Sirohi", "Sri Ganganagar", "Tonk", "Udaipur", "Ajmer", "Alwar", "Banswara", "Baran", 
    "Barmer", "Bharatpur", "Bhilwara", "Bikaner", "Bundi", "Chittorgarh", "Churu", "Dausa", 
    "Dholpur", "Dungarpur", "Hanumangarh", "Jaipur", "Jaisalmer", "Jalore", "Jhalawar", "Jhunjhunu", 
    "Jodhpur", "Karauli", "Nagaur", "Pali", "Pratapgarh", "Rajsamand", "Sawai Madhopur", "East Sikkim", 
    "North Sikkim", "South Sikkim", "West Sikkim", "Ariyalur", "Chengalpattu", "Chennai", "Coimbatore", 
    "Cuddalore", "Dharmapuri", "Dindigul", "Erode", "Kallakurichi", "Kanchipuram", "Kanyakumari", 
    "Karur", "Krishnagiri", "Madurai", "Mayiladuthurai", "Nagapattinam", "Namakkal", "Nilgiris", 
    "Perambalur", "Pudukkottai", "Ramanathapuram", "Ranipet", "Salem", "Sivaganga", "Tenkasi", 
    "Thanjavur", "Theni", "Thoothukudi", "Tiruchirappalli", "Tirunelveli", "Tirupattur", "Tiruppur", 
    "Tiruvallur", "Tiruvannamalai", "Vellore", "Viluppuram", "Virudhunagar", "Dhalai", "Gomati", 
    "Khowai", "North Tripura", "Sepahijala", "South Tripura", "Unakoti", "West Tripura", "Agra", 
    "Aligarh", "Ambedkar Nagar", "Amethi", "Amroha", "Auraiya", "Ayodhya", "Azamgarh", "Baghpat", 
    "Bahraich", "Ballia", "Balrampur", "Banda", "Barabanki", "Bareilly", "Basti", "Bhadohi", 
    "Bijnor", "Budaun", "Bulandshahr", "Chandauli", "Chitrakoot", "Deoria", "Etah", "Etawah", "Farrukhabad"
])))

def get_weather():
    city = com.get().strip()
    if not city:
        messagebox.showwarning("Warning", "Please enter a city name.")
        return
    
    api_key = '253682c0bd759acfb4255d4aa08c3dd7'  # Using existing key
    url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&APPID={api_key}'
    
    try:
        result_label.config(text="Fetching data...", fg="#666")
        win.update()
        
        response = requests.get(url)
        if response.status_code == 404:
            result_label.config(text="Error: City not found.", fg="#f44336")
            return
        
        response.raise_for_status()  
        data = response.json()
        
        temp_k = data['main']['temp']
        temp_c = temp_k - 273.15
        temp_f = temp_c * 9/5 + 32
        humidity = data['main']['humidity']
        description = data['weather'][0]['description'].capitalize()
        wind = data['wind']['speed']
        pressure = data['main']['pressure']
        country = data['sys']['country']
        
        weather_info = (
            f"City: {city}, {country}\n"
            f"Condition: {description}\n"
            f"Temp: {temp_c:.1f} °C / {temp_f:.1f} °F\n"
            f"Humidity: {humidity}% | Pressure: {pressure} hPa\n"
            f"Wind: {wind} m/s"
        )
        
        result_label.config(text=weather_info, fg="#333")
    except requests.exceptions.RequestException as e:
        result_label.config(text=f"Error: Connection issue.", fg="#f44336")
    except Exception as e:
        result_label.config(text="Error: Unexpected issue occurred.", fg="#f44336")

def on_key_release(event):
    value = event.widget.get()
    if value:
        matches = [city for city in cities if value.lower() in city.lower()]
        if matches:
            listbox_update(matches)
            listbox.place(x=200, y=115, width=200, height=120)  # Show if matches

            listbox.lift()
        else:
            listbox_update([])
            listbox.place_forget()
    else:
        listbox_update([])
        listbox.place_forget()

def listbox_update(matches):
    listbox.delete(0, END)
    for match in matches:
        listbox.insert(END, match)

def on_select(event):
    if not listbox.curselection():
        return
    index = listbox.curselection()[0]
    selected_city = listbox.get(index)
    com.delete(0, END)
    com.insert(0, selected_city)
    listbox.place_forget()
    get_weather() # Automatically fetch weather after selection


# GUI setup
win = Tk()
win.title("Weather Live")
win.config(bg="#ffffff")
win.geometry("600x450")
win.resizable(False, False)

# Header
name_label = Label(win, text="WEATHER LIVE", font=("Segoe UI", 28, "bold"), fg="#1a73e8", bg="#ffffff")
name_label.pack(pady=(30, 20))

search_frame = Frame(win, bg="#ffffff")
search_frame.pack(pady=10)

com = ttk.Entry(win, font=("Segoe UI", 12))
com.place(x=200, y=85, width=200, height=30)
com.bind('<KeyRelease>', on_key_release)


listbox = Listbox(win, font=("Segoe UI", 10), bd=1, relief="solid", highlightthickness=0)


listbox.bind('<<ListboxSelect>>', on_select)


done_button = Button(win, text="GET WEATHER", font=("Segoe UI", 10, "bold"), 
                    bg="#1a73e8", fg="white", activebackground="#1557b0", 
                    activeforeground="white", bd=0, cursor="hand2", 
                    command=get_weather)
done_button.place(x=240, y=130, width=120, height=35)


result_frame = Frame(win, bg="#f8f9fa", bd=1, relief="groove")
result_frame.place(x=50, y=200, width=500, height=200)

result_label = Label(result_frame, text="Select a city to see weather info", 
                     font=("Segoe UI", 12), wraplength=480, justify="center", 
                     bg="#f8f9fa", fg="#5f6368")
result_label.pack(expand=True, fill="both", padx=10, pady=10)

win.mainloop()

