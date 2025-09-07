from api_weather import API
import customtkinter as ctk

ctk.set_appearance_mode('Dark')
ctk.set_default_color_theme('green')


class WeatherApp(ctk.CTk, API):
    def __init__(self):
        super().__init__()
        self.title('Weather')
        self.geometry('400x500')
        self.create_widgets()

    def create_widgets(self):
        self.main_frame = ctk.CTkFrame(self, fg_color='transparent')
        self.main_frame.pack(fill='both', expand=True, padx=20, pady=20)

        self.title_label = ctk.CTkLabel(self.main_frame, text='Погода', font=ctk.CTkFont(size=24, weight='bold'))
        self.title_label.pack(pady=(0, 20))

        self.city_frame = ctk.CTkFrame(self.main_frame, fg_color='transparent')
        self.city_frame.pack(fill='x', padx=20, pady=10)

        self.city_label = ctk.CTkLabel(self.city_frame, text='Город')
        self.city_label.pack(side='left')

        self.city_entry = ctk.CTkEntry(self.city_frame, fg_color='transparent', placeholder_text='Введите город...')
        self.city_entry.pack(side='left', fill='x', expand=True, padx=(10, 0), pady=10)
        self.city_entry.bind('<Return>', lambda event: self.get_weather_api_entry)

        self.weather_frame = ctk.CTkFrame(self.main_frame, corner_radius=15, fg_color='#2b2b2b')
        self.weather_frame.pack(fill='both', expand=True)

        self.search_button = ctk.CTkButton(self.main_frame, text='Поиск', corner_radius=5,
                                           command=self.get_weather_api)
        self.search_button.pack(pady=20)

        self.weather_icon_label = ctk.CTkLabel(self.weather_frame, text='')
        self.weather_icon_label.pack(padx=(30, 10))

        self.temp_label = ctk.CTkLabel(self.weather_frame, text='-- ℃')
        self.temp_label.pack(pady=(0, 10))

        self.desc_label = ctk.CTkLabel(self.weather_frame, text='Введите город')
        self.desc_label.pack(pady=(0, 20))

        self.info_frame = ctk.CTkFrame(self.weather_frame, fg_color='transparent')
        self.info_frame.pack(fill='x', padx=20, pady=(0, 20))

        self.humidity = ctk.CTkLabel(self.info_frame, text='Влажность')
        self.humidity.grid(row=0, column=0)

        self.pressure = ctk.CTkLabel(self.info_frame, text='Давление')
        self.pressure.grid(row=0, column=1)

        self.wind = ctk.CTkLabel(self.info_frame, text='Ветер')
        self.wind.grid(row=1, column=0)



    def get_weather_api(self):
        data = self.get_weather(self.city_entry.get())

    def get_weather_api_entry(self, event):
        pass


app = WeatherApp()
app.mainloop()
