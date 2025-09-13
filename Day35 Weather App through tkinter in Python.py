# Weather App through tkinter in Python
print("Weather App Through TKinter in Python")
print(" ")

import requests
from tkinter import *
from tkinter import messagebox

# Function to get weather
def get_weather():
    city = city_entry.get().strip()
    if not city:
        messagebox.showwarning("Oops!", "Please enter a city name!")
        return

    api_key ="7630d8c7d6b062e2cd65a5414703bf20"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url, timeout=5) 
        data = response.json()

        if data.get("cod") != 200:
            messagebox.showerror("Error", f"City '{city}' not found!")
            return

        #Extracting weather details
        name = data.get("name", "Unknown")
        country = data.get("sys", {}).get("country", "")
        temp = data.get("main", {}).get("temp", "N/A")
        weather = data.get("weather", [{}])[0].get("description", "").capitalize()
        humidity = data.get("main", {}).get("humidity", "N/A")
        wind = data.get("wind", {}).get("speed", "N/A")

        #Displaying in text box
        result_box.config(state=NORMAL)
        result_box.delete("1.0", END)
        result_box.insert(END, f"📍 {name}, {country}\n")
        result_box.insert(END, f"🌡 Temp: {temp}°C\n")
        result_box.insert(END, f"🌥 Weather: {weather}\n")
        result_box.insert(END, f"💧 Humidity: {humidity}%\n")
        result_box.insert(END, f"🌬 Wind: {wind} m/s\n")
        result_box.config(state=DISABLED)

    except requests.exceptions.RequestException:
        messagebox.showerror("Error", "Network issue! Check your internet connection.")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred:\n{e}")

#Window Information
root = Tk()
root.title("Weather App")
root.geometry("500x500")
root.minsize(400, 400)
root.maxsize(700, 700)

f1=Frame(root, bg="red")
f1.pack(fill='x')
a=Label(f1, text="Weather App", fg="Black", font="georgia 20 bold")
a.pack(pady=10)

#City entry and Search button
top_frame = Frame(root, bg="teal")
top_frame.pack(fill='x', pady=30)

city_entry = Entry(top_frame, font=("Arial", 14), width=20)
city_entry.pack(side=LEFT, padx=5)
city_entry.focus()

search_btn = Button(top_frame, text="Get Weather", bg='white', font=("Arial", 11, "bold"), command=get_weather)
search_btn.pack(side=LEFT, padx=5)

#Result Text Box
result_box = Text(root, font=("Arial", 12), height=10, width=40, state=DISABLED, wrap=WORD)
result_box.pack(pady=10)

root.mainloop()
