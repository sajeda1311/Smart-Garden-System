# 🌱 Smart Garden System – IoT-Based Automated Irrigation

## 📌 Overview
The Smart Garden System is an IoT-enabled solution designed to automate plant care by monitoring soil moisture and controlling irrigation in real time. The system integrates sensors, embedded hardware (Raspberry Pi/Arduino), and a web-based interface to ensure efficient water usage and healthy plant growth without constant human intervention.

This project addresses real-world challenges such as plant maintenance during absence, water wastage, and inefficient manual irrigation.

---

## 🎯 Objectives
- Automate plant watering based on real-time soil moisture levels  
- Reduce water wastage through controlled irrigation  
- Enable remote monitoring and control via internet connectivity  
- Provide plant and soil insights based on environmental conditions  

---

## ⚙️ System Architecture

Soil Moisture Sensor → Microcontroller (Raspberry Pi / Arduino)
→ Decision Logic → Water Pump
→ Cloud / Web Interface → User Monitoring


---

## 🧠 Core Functionality

### 🌡️ Soil Moisture Detection
- Uses soil moisture sensors to continuously monitor soil condition  
- Detects whether soil is dry or sufficiently moist  

### 💧 Automated Irrigation
- Activates water pump when moisture level drops below threshold  
- Stops irrigation once optimal moisture level is reached  

### 🌐 Remote Monitoring
- Sensor data is sent to a web interface/database  
- Users can monitor system status from anywhere via Wi-Fi  

### 🌿 Smart Recommendations (Conceptual Feature)
- Suggests suitable plants based on soil type and environmental conditions  

---

## 🛠️ Technologies & Components

### 🖥️ Hardware
- Raspberry Pi / Arduino  
- Soil Moisture Sensor  
- Water Pump (Motor)  
- Breadboard and connecting wires  

### 💻 Software
- Python  
- Flask (Web Interface)  
- HTML / CSS  
- Sensor Libraries  

### 🌐 Connectivity
- Wi-Fi / Internet-based communication  
- Remote dashboard access  

---

## 🚀 Key Features
- Real-time soil moisture monitoring  
- Automatic plant watering system  
- Remote access and system control  
- Low-cost and scalable solution  
- Reduces manual effort and plant maintenance dependency  

---

## ⚠️ Challenges Faced
- Ensuring accurate soil moisture readings  
- Handling unreliable sensor values  
- Maintaining stable network connectivity  
- Integrating hardware with software systems  

---

## 📊 Applications
- Home gardens  
- Agricultural farms  
- Plant nurseries  
- Smart agriculture systems  

---

## 📚 What I Learned
- Embedded system design and sensor integration  
- Real-time decision-making systems  
- IoT communication and remote monitoring  
- Hardware–software integration  
- Building practical, real-world automation systems  

---

## 📈 Future Scope
- Mobile app integration for real-time alerts  
- MQTT-based communication for efficiency  
- AI-based plant health prediction  
- Weather-based smart irrigation  
- Integration with cloud platforms (Azure IoT / AWS IoT)  

---

## 🔐 Security Note
Sensitive credentials such as WiFi passwords and API keys should not be exposed. Use environment variables or secure configuration methods.

---

## 👩‍💻 Author
**Sajedabanu Patel**  
MSc Computer Science  
Memorial University of Newfoundland  

---

## ⭐ If you found this useful
Feel free to ⭐ the repository and connect!