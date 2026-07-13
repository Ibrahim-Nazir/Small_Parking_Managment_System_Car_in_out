import streamlit as st
import time
import json
from pathlib import Path
from abc import ABC, abstractmethod

# --- Page Configuration ---
st.set_page_config(
    page_title="ProPark | Management System",
    page_icon="🅿️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Theme Customization (Professional Styling) ---
st.markdown("""
    <style>
        /* Main background and font styling */
        .reportview-container {
            background: #f8f9fa;
        }
        /* Custom card styling for metrics */
        .metric-card {
            background-color: #ffffff;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
            border-left: 5px solid #10b981;
            text-align: center;
        }
        .metric-value {
            font-size: 2rem;
            font-weight: bold;
            color: #1f2937;
        }
        .metric-label {
            font-size: 0.9rem;
            color: #6b7280;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
    </style>
""", unsafe_allow_html=True)

# --- Database Section ---
SCRIPT_DIR = Path(__file__).parent 
DATABASE = SCRIPT_DIR / "Parking_Data.json"

def load_data():
    default_data = {"Bike": [], "Car": [], "Truck": []}
    if DATABASE.exists():
        with open(DATABASE, 'r') as f:
            content = f.read()
            if content:
                return json.loads(content)
    return default_data

def save_data(data):
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)

# Load data into session state to keep it reactive
if "parking_data" not in st.session_state:
    st.session_state.parking_data = load_data()

# --- Object-Oriented Logic Section ---
class Vehicle(ABC):
    def __init__(self, name, plate_no, driver, contact):
        self._Vehicle_Name = name
        self._Vehicle_Num = plate_no
        self._Driver_Name = driver
        self._Contact_Num = contact
        self._Token_Num = self._generate_token()
        self._Raw_Time = time.time()
        self._Enter_Timing = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())

    def _generate_token(self):
        all_tokens = [0]
        for category in st.session_state.parking_data:
            for vehicle in st.session_state.parking_data[category]:
                all_tokens.append(vehicle.get("Token Num", 0))
        return max(all_tokens) + 1

    @abstractmethod
    def save_to_db(self):
        pass

class MotorBike(Vehicle):
    def save_to_db(self):
        record = {
            "Vehicle Name": self._Vehicle_Name,
            "Vehicle Number": self._Vehicle_Num,
            "Driver Name": self._Driver_Name,
            "Contact Number": self._Contact_Num,
            "Token Num": self._Token_Num, 
            "Entery Timing": self._Enter_Timing,
            "Raw Timestamp": self._Raw_Time
        }
        st.session_state.parking_data['Bike'].append(record)
        save_data(st.session_state.parking_data)
        return self._Token_Num, self._Enter_Timing

class Car(Vehicle):
    def save_to_db(self):
        record = {
            "Vehicle Name": self._Vehicle_Name,
            "Vehicle Number": self._Vehicle_Num,
            "Driver Name": self._Driver_Name,
            "Contact Number": self._Contact_Num,
            "Token Num": self._Token_Num, 
            "Entery Timing": self._Enter_Timing,
            "Raw Timestamp": self._Raw_Time
        }
        st.session_state.parking_data['Car'].append(record)
        save_data(st.session_state.parking_data)
        return self._Token_Num, self._Enter_Timing

class Truck(Vehicle):
    def save_to_db(self):
        record = {
            "Vehicle Name": self._Vehicle_Name,
            "Vehicle Number": self._Vehicle_Num,
            "Driver Name": self._Driver_Name,
            "Contact Number": self._Contact_Num,
            "Token Num": self._Token_Num, 
            "Entery Timing": self._Enter_Timing,
            "Raw Timestamp": self._Raw_Time
        }
        st.session_state.parking_data['Truck'].append(record)
        save_data(st.session_state.parking_data)
        return self._Token_Num, self._Enter_Timing

# --- Helper Functions ---
def calculate_charges(entry_timestamp, category):
    total_sec = time.time() - entry_timestamp
    total_minutes = total_sec / 60
    
    if category == "Bike":
        return round(total_minutes * 0.35, 2)
    elif category == "Car":
        return round(total_minutes * 0.70, 2)
    else:
        return round(total_minutes * 1.30, 2)

# --- Main Application UI ---
def main():
    # Header Banner
    st.title("🅿️ Parking Managment Dashboard")
    st.subheader("Parking Management & Billing Console")
    st.markdown("---")

    # Top Level KPI Metrics Cards
    data = st.session_state.parking_data
    total_parked = len(data['Bike']) + len(data['Car']) + len(data['Truck'])
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f'<div class="metric-card" style="border-left-color: #3b82f6;"><div class="metric-value">{len(data["Bike"])}</div><div class="metric-label">🏍️ Motor Bikes</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="metric-card" style="border-left-color: #10b981;"><div class="metric-value">{len(data["Car"])}</div><div class="metric-label">🚗 Cars</div></div>', unsafe_allow_html=True)
    with col3:
        st.markdown(f'<div class="metric-card" style="border-left-color: #f59e0b;"><div class="metric-value">{len(data["Truck"])}</div><div class="metric-label">🚛 Trucks</div></div>', unsafe_allow_html=True)
    with col4:
        st.markdown(f'<div class="metric-card" style="border-left-color: #6b7280; background-color: #f3f4f6;"><div class="metric-value">{total_parked}</div><div class="metric-label">📊 Total Active</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Sidebar Navigation Controls
    st.sidebar.image("https://img.icons8.com/fluency/96/parking.png", width=80)
    st.sidebar.title("Action Panel")
    operation = st.sidebar.radio("Select Action:", ["📥 Vehicle Entry", "📤 Vehicle Exit", "📋 Live Directory"])

    # --- Feature 1: Vehicle Entry Hub ---
    if operation == "📥 Vehicle Entry":
        st.header("New Vehicle Check-In")
        
        with st.form("entry_form", clear_on_submit=True):
            v_type = st.selectbox("Vehicle Classification", ["Bike", "Car", "Loader Truck"])
            
            c1, c2 = st.columns(2)
            with c1:
                v_name = st.text_input("Vehicle Model/Name", placeholder="e.g. Honda Civic")
                v_num = st.text_input("License Plate Number", placeholder="e.g. ABC-1234")
            with c2:
                d_name = st.text_input("Driver's Full Name")
                d_phone = st.text_input("Contact Mobile Number")
                
            submit_btn = st.form_submit_button("Generate Entry Token & Save")
            
            if submit_btn:
                if not (v_name and v_num and d_name and d_phone):
                    st.error("❌ Mandatory Field Missing: Please fulfill all parameters.")
                else:
                    if v_type == "Bike":
                        obj = MotorBike(v_name, v_num, d_name, d_phone)
                    elif v_type == "Car":
                        obj = Car(v_name, v_num, d_name, d_phone)
                    else:
                        obj = Truck(v_name, v_num, d_name, d_phone)
                    
                    token, entry_time = obj.save_to_db()
                    
                    # Receipt Output Pop-up Box
                    st.success("✅ Records successfully committed to database.")
                    st.markdown("### 🎫 Print Receipt Preview")
                    st.info(f"""
                    **Token ID:** {token}  
                    **Classification:** {v_type}  
                    **Vehicle Name:** {v_name}  
                    **Plate Registry:** {v_num}  
                    **Timestamp Checked:** {entry_time}
                    """)
                    st.rerun()

    # --- Feature 2: Vehicle Exit Hub ---
    elif operation == "📤 Vehicle Exit":
        st.header("Vehicle Checkout & Invoice Settlement")
        
        token_to_find = st.number_input("Scan / Enter Token Number:", min_value=1, step=1, value=1)
        search_btn = st.button("Query Registry Bills", type="primary")
        
        if search_btn:
            vehicle_found = False
            for category in st.session_state.parking_data:
                for vehicle in st.session_state.parking_data[category]:
                    if vehicle["Token Num"] == token_to_find:
                        vehicle_found = True
                        
                        # Calculate Financial Settlements
                        charges = calculate_charges(vehicle['Raw Timestamp'], category)
                        
                        st.markdown("### 🧾 System Generated Invoice")
                        col_a, col_b = st.columns(2)
                        with col_a:
                            st.write(f"**Token Sequence:** {vehicle['Token Num']}")
                            st.write(f"**Registered Name:** {vehicle['Vehicle Name']}")
                            st.write(f"**Plate Identity:** {vehicle['Vehicle Number']}")
                        with col_b:
                            st.write(f"**Initial Check-In:** {vehicle['Entery Timing']}")
                            st.markdown(f"### **Total Fees Due: RS{charges}**")
                        
                        # Trigger Removal & Re-Save Database Actions
                        st.session_state.parking_data[category].remove(vehicle)
                        save_data(st.session_state.parking_data)
                        st.success(f"💳 Transaction Finalized! Vehicle with Token #{token_to_find} has exited safely.")
                        st.balloons()
                        break
                if vehicle_found:
                    break
                    
            if not vehicle_found:
                st.error(f"🔍 Invalid Query token: '{token_to_find}' matches no outstanding vehicles.")

    # --- Feature 3: Real-Time Live Directory ---
    elif operation == "📋 Live Directory":
        st.header("Live Fleet Inventory View")
        
        category_choice = st.selectbox("Filter Directory View By Category", ["All", "Bike", "Car", "Truck"])
        
        def display_table(cat_key):
            fleet_list = st.session_state.parking_data.get(cat_key, [])
            if fleet_list:
                # Clean up structure slightly before pushing to clean grid UI
                viewable_list = []
                for item in fleet_list:
                    viewable_list.append({
                        "Token No": item["Token Num"],
                        "Model": item["Vehicle Name"],
                        "License Plate": item["Vehicle Number"],
                        "Driver": item["Driver Name"],
                        "Contact Info": item["Contact Number"],
                        "Checked-In At": item["Entery Timing"]
                    })
                st.write(f"#### Active {cat_key} Standings ({len(viewable_list)})")
                st.dataframe(viewable_list, use_container_width=True)
            else:
                st.caption(f"No vehicles found parked within the '{cat_key}' sector.")

        if category_choice == "All":
            for cat in ["Bike", "Car", "Truck"]:
                display_table(cat)
                st.markdown("---")
        else:
            display_table(category_choice)

if __name__ == "__main__":
    main()