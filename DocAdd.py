from tkinter import *
from tkinter import messagebox, ttk
from PIL import ImageTk, Image
import json

# JSON-like data structure - can be easily loaded from external JSON file
DOCTORS_DATA = {
    "palakkad": {
        "cardiologist": [
            {
                "name": "Dr. Enosh",
                "qualification": "MBBS,MD,DM cardiology",
                "specialty": "Cardiologist",
                "hospital": "Govt. Hospital,near Stadium,palakkad",
                "time_slot": "2PM to 5 PM",
                "phone": "04912210767"
            },
            {
                "name": "Dr. Supradeep",
                "qualification": "MBBS , MD(general medicine), DM(cardiology)",
                "specialty": "Cardiologist",
                "hospital": "Multi speciality , kanjikode",
                "time_slot": "11 AM to 2PM , 7PM to 8 30 PM",
                "phone": "0491 2269896"
            },
            {
                "name": "Dr Madhumita Ramesh",
                "qualification": "MD ,senior consultant , DM",
                "specialty": "Cardiologist",
                "hospital": "Medico Global (medical college) , palakkad",
                "time_slot": "11 30 AM to 1PM , 3PM to 4 30 PM",
                "phone": "0491 2296787"
            }
        ],
        "emergency medicine and trauma": [
            {
                "name": "Dr.Vishwa Tej",
                "qualification": "MBBS, DNB(Emergency medicine)",
                "specialty": "EMERGENCY MEDICINE AND TRAUMA",
                "hospital": "Govt ,near stadium, Palakkad",
                "time_slot": "10AM to 2PM,3PM to 5PM",
                "phone": "0491 2511967"
            },
            {
                "name": "Dr Vivek Mishra",
                "qualification": "MBBS",
                "specialty": "EMERGENCY MEDICINE AND TRAUMA",
                "hospital": "Multi speciality , Kanjikode",
                "time_slot": "10 AM to 2 PM",
                "phone": "0491 2390967"
            },
            {
                "name": "Dr Hema Chandran",
                "qualification": "MBBS",
                "specialty": "EMERGENCY MEDICINE AND TRAUMA",
                "hospital": "District hospital , near Bus stand , palakkad",
                "time_slot": "10am to 2pm, 6pm to 8pm",
                "phone": "0491 2317965"
            }
        ],
        "general physician": [
            {
                "name": "Dr Shalini Pandey",
                "qualification": "MBBS",
                "specialty": "GENERAL PHYSICIAN",
                "hospital": "Govt ,near stadium, Palakkad",
                "time_slot": "9AM to 2PM,3PM to 5PM",
                "phone": "0491 2238061"
            },
            {
                "name": "Dr Zakir Jahan",
                "qualification": "MBBS",
                "specialty": "GENERAL PHYSICIAN",
                "hospital": "Multi speciality , Kanjikode",
                "time_slot": "9am to 1pm,7pm to 8:30pm",
                "phone": "0491 2378167"
            },
            {
                "name": "Dr Bindal",
                "qualification": "MBBS , PGC( chest and TB)",
                "specialty": "GENERAL PHYSICIAN",
                "hospital": "General Clinic , palakkad",
                "time_slot": "9am to 1pm, 5:30pm to 8:30pm",
                "phone": "0491 2342967"
            }
        ],
        "obstetrics and gynaecology": [
            {
                "name": "Dr Peehuna Datta",
                "qualification": "Senior consultant",
                "specialty": "Obstetrics and Gynaecologist",
                "hospital": "Govt ,near stadium, Palakkad",
                "time_slot": "9:30AM to 3PM",
                "phone": "0491 2318967"
            },
            {
                "name": "Dr Sitara Chowhan",
                "qualification": "Consultant gynaecologist, MBBS , DGO",
                "specialty": "Obstetrics and Gynaecologist",
                "hospital": "Multi speciality , Kanjikode",
                "time_slot": "9am to 5pm",
                "phone": "0491 2200667"
            },
            {
                "name": "Dr Janvi Suresh",
                "qualification": "MBBS , DGO",
                "specialty": "Obstetrics and Gynaecologist",
                "hospital": "Medico global(medical college),PALAKKAD",
                "time_slot": "9am to 5pm",
                "phone": "0491 2298957"
            }
        ],
        "radiology": [
            {
                "name": "Dr Amit Aggarwal",
                "qualification": "MBBS , DMRD , Consultant Radiologist",
                "specialty": "Radiologist",
                "hospital": "Govt ,near stadium, Palakkad",
                "time_slot": "9AM to 1PM,5PM to 6:30PM",
                "phone": "0491 2298767"
            },
            {
                "name": "Dr Mitsuri",
                "qualification": "MBBS , DMRD",
                "specialty": "Radiologist",
                "hospital": "Multi speciality , Palakkad",
                "time_slot": "10AM to 1PM, 4PM to 5PM",
                "phone": "0491 2378787"
            },
            {
                "name": "Dr Sudeep Rathod",
                "qualification": "MBBS , DMRD",
                "specialty": "Radiologist",
                "hospital": "Medico global(medical college),PALAKKAD",
                "time_slot": "10AM to 1PM,3PM to 5:30PM",
                "phone": "0491 2289067"
            }
        ],
        "ent": [
            {
                "name": "Dr Mitesh Patel",
                "qualification": "MBBs , DNB ,D.L.O",
                "specialty": "ENT",
                "hospital": "Govt ,near stadium, Palakkad",
                "time_slot": "11AM to 1PM,6PM to 7:30PM",
                "phone": "0491 2234967"
            },
            {
                "name": "Dr Kalpana Mehan",
                "qualification": "MBBs , MS (ENT) , DNB",
                "specialty": "ENT",
                "hospital": "Multi speciality , Kanjikode",
                "time_slot": "11am to 1pm, 6pm to 7:30pm",
                "phone": "0491 2254967"
            },
            {
                "name": "Dr David",
                "qualification": "MBBS , MS (ENT)",
                "specialty": "ENT",
                "hospital": "Clinic , Palakkad",
                "time_slot": "11am to 1pm,6:30pm to 8:30pm",
                "phone": "0491 2278967"
            }
        ]
    },
    "kozhikode": {
        "cardiologist": [
            {
                "name": "Dr. SatyaNarayanaRao",
                "qualification": "MBBS,MD,MS",
                "specialty": "Cardiologist",
                "hospital": "Government hospital,Kozhikode",
                "time_slot": "8:00 AM-5:00 PM",
                "phone": "0471 2318744"
            },
            {
                "name": "Dr. Hema Sunder Gupta",
                "qualification": "Senior Consultant ,MBBS,MD,MS(Cardiology)",
                "specialty": "Cardiologist",
                "hospital": "Starcare,Kozhikode,, 673017",
                "time_slot": "4:30 PM-11.30 PM",
                "phone": "0471 2975498"
            },
            {
                "name": "Dr. Vaibhav Mittal",
                "qualification": "MBBS",
                "specialty": "Cardiologist",
                "hospital": "Baby Memorial College,kozhikode",
                "time_slot": "8:30AM-2PM",
                "phone": "0471 2237695"
            }
        ],
        "emergency medicine and trauma": [
            {
                "name": "Dr. Hrishikesh Parappol",
                "qualification": "MBBS, DNB(Emergency medicine)",
                "specialty": "EMERGENCY MEDICINE AND TRAUMA",
                "hospital": "Govt ,near stadium, Kozhikode",
                "time_slot": "8AM-5PM",
                "phone": "0471 2157952"
            },
            {
                "name": "Dr.Divyasree",
                "qualification": "MBBS",
                "specialty": "EMERGENCY MEDICINE AND TRAUMA",
                "hospital": "Multi speciality , Kozhikode",
                "time_slot": "8AM-2PM",
                "phone": "0471 2495813"
            },
            {
                "name": "Dr. Ashok Sudhakaran",
                "qualification": "MBBS",
                "specialty": "EMERGENCY MEDICINE AND TRAUMA",
                "hospital": "Kozhikode CoOperative Hospital,Kozhikode",
                "time_slot": "3PM-8PM",
                "phone": "0471 2725498"
            }
        ],
        "general physician": [
            {
                "name": "Dr.Somesh Nambiar",
                "qualification": "MBBS, MD in General Medicine",
                "specialty": "GENERAL PHYSICIAN",
                "hospital": "Baby Memorial Hospital,Kozhikode",
                "time_slot": "8PM-2PM",
                "phone": "0471 2917575"
            },
            {
                "name": "Dr.Radhakrishnan Ellath",
                "qualification": "MBBS,MD",
                "specialty": "GENERAL PHYSICIAN",
                "hospital": "Government hospital   Kozhikode",
                "time_slot": "1PM-6:30PM",
                "phone": "0471 2834473"
            },
            {
                "name": "Dr.Hamood harthi",
                "qualification": "MSc in Physiology",
                "specialty": "GENERAL PHYSICIAN",
                "hospital": "Malabar Hospital,Kozhikode",
                "time_slot": "5PM-10PM",
                "phone": "0471 2382869"
            }
        ],
        "obstetrics and gynaecology": [
            {
                "name": "Dr. Abdul Vadoodh",
                "qualification": "MBBS, DNB Gynecology",
                "specialty": "Obstetrics and Gynaecologist",
                "hospital": "Government Women Hospital,Kozhikode",
                "time_slot": "11AM-5PM",
                "phone": "0471 2468629"
            },
            {
                "name": "Dr. Greeshma Chandran",
                "qualification": "MBBS, MD Gynecology",
                "specialty": "Obstetrics and Gynaecologist",
                "hospital": "Starcare Hospital,Kozhikode",
                "time_slot": "3PM-5PM",
                "phone": "0491 2200667"
            },
            {
                "name": "Dr. Radhamani",
                "qualification": "MBBS,MD Gynecology",
                "specialty": "Obstetrics and Gynaecologist",
                "hospital": "Malabar Hospital,Kozhikode",
                "time_slot": "10AM-12PM",
                "phone": "0471 2154458"
            }
        ],
        "radiology": [
            {
                "name": "Dr.Asish Mehra",
                "qualification": "MBBS, PG in Radiology",
                "specialty": "Radiologist",
                "hospital": "Government hospital,Kozhikode",
                "time_slot": "10AM-4PM",
                "phone": "0471 2815378"
            },
            {
                "name": "Shibu Mannarath",
                "qualification": "Doctor Of Medicine",
                "specialty": "Radiologist",
                "hospital": "IQRAA Imaging Kozhikode",
                "time_slot": "24hrs",
                "phone": "0471 2654698"
            },
            {
                "name": "Dr. Surya Sudhakaran",
                "qualification": "MBBS, MS Radiology",
                "specialty": "Radiologist",
                "hospital": "Starcare Hospital, Kozhikode",
                "time_slot": "6PM-10PM",
                "phone": "0471 2268726"
            }
        ],
        "ent": [
            {
                "name": "Dr. Aneesh Mishra",
                "qualification": "MBBS, MS ENT",
                "specialty": "ENT",
                "hospital": "Government hospital,Kozhikode",
                "time_slot": "9AM-3PM",
                "phone": "0471 2697125"
            },
            {
                "name": "Dr. Umesh Pavukandy",
                "qualification": "MBBS,PG ENT",
                "specialty": "ENT",
                "hospital": "Malabar Hospital,Kozhikode",
                "time_slot": "1PM-8PM",
                "phone": "0471 2572568"
            },
            {
                "name": "Dr. Amal Thomas",
                "qualification": "MBBS, MS ENT",
                "specialty": "ENT",
                "hospital": "Baby Memorial College,Kozhikode",
                "time_slot": "10AM-4PM",
                "phone": "0471 2788951"
            }
        ]
    }
}

class Doctor:
    """Class to represent a doctor with their details"""
    def __init__(self, doctor_dict):
        for key, value in doctor_dict.items():
            setattr(self, key, value)

class DoctorDirectoryApp:
    def __init__(self, root):
        self.root = root
        self.setup_window()
        self.load_data()
        self.create_scrollable_interface()
        self.current_labels = []
        
    def setup_window(self):
        """Setup main window properties"""
        self.root.title("Doctor Directory - Find Your Healthcare Provider")
        try:
            icon = PhotoImage(file='doctor.png')
            self.root.iconphoto(True, icon)
        except:
            pass
        self.root.geometry("800x600")
        self.root.configure(background="#E8F4FD")
        
    def create_scrollable_interface(self):
        """Create the main scrollable interface"""
        # Create main frame with scrollbar
        self.main_frame = Frame(self.root, bg="#E8F4FD")
        self.main_frame.pack(fill=BOTH, expand=1)
        
        # Create canvas
        self.canvas = Canvas(self.main_frame, bg="#E8F4FD")
        self.canvas.pack(side=LEFT, fill=BOTH, expand=1)
        
        # Add scrollbar to canvas
        self.scrollbar = ttk.Scrollbar(self.main_frame, orient=VERTICAL, command=self.canvas.yview)
        self.scrollbar.pack(side=RIGHT, fill=Y)
        
        # Configure canvas
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.bind('<Configure>', lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        
        # Create scrollable frame inside canvas
        self.scrollable_frame = Frame(self.canvas, bg="#E8F4FD")
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        
        # Bind mousewheel to canvas for scrolling
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.root.bind("<MouseWheel>", self._on_mousewheel)
        
        # Create widgets in the scrollable frame
        self.create_widgets()
        
        # Update scroll region after creating widgets
        self.root.after(100, self.update_scroll_region)
    
    def _on_mousewheel(self, event):
        """Handle mouse wheel scrolling"""
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    def update_scroll_region(self):
        """Update the scroll region to encompass all widgets"""
        self.scrollable_frame.update_idletasks()
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    
    def load_data(self):
        """Load doctor data from JSON-like structure"""
        self.doctors = {}
        
        for city, specialties in DOCTORS_DATA.items():
            self.doctors[city] = {}
            for specialty, doctors_list in specialties.items():
                self.doctors[city][specialty] = [
                    Doctor(doctor_data) for doctor_data in doctors_list
                ]
        
        # Create lookup dictionaries for dropdowns
        self.cities = list(self.doctors.keys())
        self.all_specialties = set()
        for city_specialties in self.doctors.values():
            self.all_specialties.update(city_specialties.keys())
        self.specialties = sorted(list(self.all_specialties))
    
    def create_widgets(self):
        """Create all GUI widgets with improved styling"""
        # Use scrollable_frame instead of root for all widgets
        parent = self.scrollable_frame
        
        # Title
        title_label = Label(parent, text="🏥 Doctor Directory", 
                           font=("Helvetica", 18, "bold"), 
                           bg="#E8F4FD", fg="#2C3E50")
        title_label.grid(row=0, column=0, columnspan=4, pady=15)
        
        # Location dropdown
        Label(parent, text="📍 Select City:", 
              font=("Helvetica", 12, "bold"), 
              bg="#E8F4FD", fg="#34495E").grid(row=1, column=0, pady=10, padx=10, sticky=E)
        
        self.location_var = StringVar()
        self.location_dropdown = ttk.Combobox(parent, textvariable=self.location_var, 
                                            values=[city.title() for city in self.cities],
                                            state="readonly", width=25, font=("Helvetica", 11))
        self.location_dropdown.grid(row=1, column=1, pady=10, padx=10, sticky=W)
        self.location_dropdown.bind('<<ComboboxSelected>>', self.on_location_change)
        
        # Specialty dropdown
        Label(parent, text="👩‍⚕️ Select Specialty:", 
              font=("Helvetica", 12, "bold"), 
              bg="#E8F4FD", fg="#34495E").grid(row=1, column=2, pady=10, padx=10, sticky=E)
        
        self.specialty_var = StringVar()
        self.specialty_dropdown = ttk.Combobox(parent, textvariable=self.specialty_var,
                                             values=[], state="readonly", width=25, font=("Helvetica", 11))
        self.specialty_dropdown.grid(row=1, column=3, pady=10, padx=10, sticky=W)
        
        # Search button with improved styling
        search_btn = Button(parent, text="🔍 Search Doctors", 
                           command=self.search_doctors,
                           font=("Helvetica", 12, "bold"),
                           bg="#3498DB", fg="white", 
                           relief=RAISED, bd=2, padx=20, pady=5)
        search_btn.grid(row=2, column=0, columnspan=4, pady=15)
        
        # Clear button
        clear_btn = Button(parent, text="🔄 Reset Form", 
                          command=self.reset_form,
                          font=("Helvetica", 10, "bold"),
                          bg="#E74C3C", fg="white", 
                          relief=RAISED, bd=2, padx=15, pady=3)
        clear_btn.grid(row=6, column=0, columnspan=4, pady=10)
        
        # Result frames with better styling
        self.frames = []
        for i in range(3):
            frame = LabelFrame(parent, text=f"Doctor {i+1}", 
                              bg="#FFFFFF", fg="#2C3E50",
                              font=("Helvetica", 11, "bold"),
                              padx=20, pady=15, relief=GROOVE, bd=2)
            frame.grid(row=3+i, column=0, columnspan=4, pady=8, padx=20, sticky="ew")
            self.frames.append(frame)
        
        # Configure grid weights for responsiveness
        for i in range(4):
            parent.columnconfigure(i, weight=1)
    
    def on_location_change(self, event=None):
        """Update specialty dropdown when location changes"""
        selected_city_display = self.location_var.get()
        selected_city = selected_city_display.lower()
        
        print(f"Location changed to: '{selected_city_display}' (key: '{selected_city}')")
        
        if selected_city in self.doctors:
            city_specialties = list(self.doctors[selected_city].keys())
            # Convert specialty keys to display format
            display_specialties = []
            for spec in city_specialties:
                display_spec = spec.title()
                display_specialties.append(display_spec)
                
            print(f"Setting specialty dropdown values: {display_specialties}")
            self.specialty_dropdown['values'] = display_specialties
            self.specialty_var.set('')  # Clear previous selection
        else:
            print(f"City '{selected_city}' not found in doctors data")
            self.specialty_dropdown['values'] = []
    
    def search_doctors(self):
        """Search and display doctors based on dropdown selections"""
        # Don't clear dropdown selections, only clear previous results
        for label in self.current_labels:
            try:
                label.destroy()
            except:
                pass
        self.current_labels.clear()
        
        # Reset frame titles
        for i, frame in enumerate(self.frames):
            frame.config(text=f"Doctor {i+1}")
        
        location_display = self.location_var.get().strip()
        specialty_display = self.specialty_var.get().strip()
        
        # Debug prints to help troubleshoot
        print(f"Location display: '{location_display}'")
        print(f"Specialty display: '{specialty_display}'")
        
        if not location_display or not specialty_display:
            self.show_error("❌ Please select both city and specialty")
            return
        
        # Convert display values back to data keys
        location = location_display.lower()
        specialty = specialty_display.lower()
        
        # Handle specialty name mappings
        specialty_mapping = {
            "obstetrics and gynaecology": "obstetrics and gynaecology",
            "emergency medicine and trauma": "emergency medicine and trauma", 
            "general physician": "general physician",
            "cardiologist": "cardiologist",
            "radiology": "radiology",
            "ent": "ent"
        }
        
        # Use mapping if available, otherwise use the specialty as-is
        specialty_key = specialty_mapping.get(specialty, specialty)
        
        print(f"Looking for location: '{location}' and specialty: '{specialty_key}'")
        print(f"Available cities: {list(self.doctors.keys())}")
        if location in self.doctors:
            print(f"Available specialties in {location}: {list(self.doctors[location].keys())}")
        
        try:
            if location not in self.doctors:
                available_cities = ", ".join([city.title() for city in self.doctors.keys()])
                raise ValueError(f"Location not available. Available cities: {available_cities}")
            
            if specialty_key not in self.doctors[location]:
                available_specialties = ", ".join([spec.title() 
                                                 for spec in self.doctors[location].keys()])
                raise ValueError(f"Specialty '{specialty_display}' not available in {location.title()}. Available specialties: {available_specialties}")
            
            doctors = self.doctors[location][specialty_key]
            if not doctors:
                raise ValueError("No doctors found for the selected criteria")
                
            self.display_doctors(doctors, location.title(), specialty_display)
            
        except ValueError as e:
            self.show_error(str(e))
    
    def display_doctors(self, doctors, city, specialty):
        """Display doctor information in frames with better formatting"""
        # Update frame titles to show search criteria
        for i, doctor in enumerate(doctors[:3]):
            if i < len(self.frames):
                self.frames[i].config(text=f"👨‍⚕️ {specialty} in {city} - Doctor {i+1}")
                self.create_doctor_labels(self.frames[i], doctor)
        
        # Show success message if doctors found
        if doctors:
            success_label = Label(self.scrollable_frame, 
                                text=f"✅ Found {len(doctors)} doctor(s) for {specialty} in {city}",
                                font=("Helvetica", 11, "bold"),
                                bg="#E8F4FD", fg="#27AE60")
            success_label.grid(row=2, column=0, columnspan=4, pady=(0, 10))
            self.current_labels.append(success_label)
            
        # Update scroll region after adding new content
        self.update_scroll_region()
    
    def create_doctor_labels(self, frame, doctor):
        """Create labels for a single doctor with improved formatting"""
        display_fields = [
            ("name", "👨‍⚕️ ", "bold"),
            ("qualification", "🎓 ", "normal"), 
            ("specialty", "🏥 ", "normal"),
            ("hospital", "🏢 ", "normal"),
            ("time_slot", "⏰ ", "normal"),
            ("phone", "📞 ", "normal")
        ]
        
        for row, (field, icon, weight) in enumerate(display_fields):
            value = getattr(doctor, field, 'N/A')
            text = f"{icon}{value}"
            
            font_config = ("Helvetica", 11 if row == 0 else 10, weight)
            fg_color = "#2C3E50" if row == 0 else "#34495E"
            
            label = Label(frame, text=text, bg="#FFFFFF", 
                         font=font_config, fg=fg_color, anchor="w")
            label.grid(row=row, column=0, sticky="w", pady=2)
            self.current_labels.append(label)
    
    def show_error(self, message):
        """Display error message with better styling"""
        if self.frames:
            self.frames[0].config(text="❌ Error")
            error_label = Label(self.frames[0], text=message, 
                              bg="#FFFFFF", fg="#E74C3C", 
                              font=("Helvetica", 12, "bold"), wraplength=600)
            error_label.grid(row=0, column=0, columnspan=4, pady=20)
            self.current_labels.append(error_label)
    
    def clear_results(self):
        """Clear all displayed results but keep dropdown selections"""
        for label in self.current_labels:
            try:
                label.destroy()
            except:
                pass
        self.current_labels.clear()
        
        # Reset frame titles
        for i, frame in enumerate(self.frames):
            frame.config(text=f"Doctor {i+1}")
    
    def reset_form(self):
        """Reset the entire form including dropdown selections"""
        self.clear_results()
        # Clear dropdown selections
        self.location_var.set('')
        self.specialty_var.set('')
        self.specialty_dropdown['values'] = []

def main():
    root = Tk()
    app = DoctorDirectoryApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()