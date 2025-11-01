# 🎙️ Real-Time Speech Recognition System with MySQL Integration

## 🧩 Overview
This project is a **real-time speech recognition system** built using **Python** that captures spoken input from the microphone, converts it into English text, displays it in a graphical user interface (GUI), and stores all recognized text into a **MySQL database** for later analysis.

It integrates **speech processing**, **graphical UI**, and **database management**, offering a powerful demonstration of how artificial intelligence can be applied in practical human-computer interaction systems.

---

## 🚀 Features
- 🎤 **Real-Time Speech Recognition** – Converts live audio input into text using Google’s Speech Recognition API.  
- 💾 **Database Integration** – Automatically stores recognized speech into a MySQL database.  
- 🪟 **Interactive GUI** – Built with Tkinter featuring a scrollable text display area.  
- 🔄 **Multithreading Support** – Keeps the GUI responsive during recognition.  
- 🧾 **Recent Data Retrieval** – Displays the 5 most recent recognized speech entries from the database.

---

## ⚙️ Technologies Used
| Category | Tools / Libraries |
|-----------|-------------------|
| **Programming Language** | Python |
| **GUI Framework** | Tkinter |
| **Speech Recognition** | SpeechRecognition |
| **Database** | MySQL |
| **Database Connector** | mysql-connector-python |
| **Concurrency** | Threading |

---

## 🧠 System Architecture
```
+--------------------------+
|   Microphone Input       |
+------------+-------------+
             |
             v
+--------------------------+
|   SpeechRecognition API  |
+------------+-------------+
             |
             v
+--------------------------+
|     Tkinter GUI Output   |
+------------+-------------+
             |
             v
+--------------------------+
|  MySQL Database Storage  |
+--------------------------+
```

---

## 🗄️ Database Setup (MySQL)
Before running the Python program, create the database and table using this SQL script:

```sql
DROP DATABASE IF EXISTS `sql_university`;
CREATE DATABASE `sql_university`;

CREATE DATABASE speech_db;
USE speech_db;

CREATE TABLE recognized_speech (
    id INT AUTO_INCREMENT PRIMARY KEY,
    text TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

> ⚠️ **Important:** Replace `'your_password'` in the Python script with your actual MySQL root password.

---

## 💻 Python Code Configuration
```python
db_config = {
    'user': 'root',
    'password': 'your_password',
    'host': 'localhost',
    'database': 'speech_db'
}
```

---

## ▶️ How to Run the Project

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/Speech-Recognition-System.git
cd Speech-Recognition-System
```

### Step 2: Install Required Libraries
```bash
pip install speechrecognition mysql-connector-python
```

### Step 3: Configure Database
Ensure your MySQL Server is running and that you’ve created the database `speech_db` using the SQL code above.

### Step 4: Run the Application
```bash
python speech_recognition_gui.py
```

### Step 5: Use the GUI
- Click **“Start Recognition”** to begin capturing voice input.
- Speak clearly into your microphone.
- Click **“Show DB Results”** to view the latest recognized speech entries stored in the database.

---

## 🧩 Example Output
```
Listening...
Recognized: Hello, my name is Nisrine
--- Latest DB Entries ---
Hello, my name is Nisrine
How are you today
Speech recognition system test
```

---

## 🧠 Code Summary

### Key Functionalities
- **Speech Recognition:** Uses `speech_recognition` library and Google API to transcribe voice to text.  
- **GUI Interface:** Tkinter GUI with `ScrolledText` widget to display results.  
- **MySQL Integration:** Saves recognized speech text and retrieves the 5 most recent entries.  
- **Multithreading:** Ensures GUI remains responsive while the recognition thread runs in the background.

---

## 🌟 Future Enhancements
- 🌐 Add **multilingual support** (English, French, Chinese, etc.)  
- 🗣️ Integrate **Text-to-Speech (TTS)** for voice feedback  
- 📊 Create a **web dashboard** for analyzing recognition history  
- ☁️ Deploy on **Flask or Streamlit** for web use  
- 🔍 Store **confidence scores** and speaker metadata for better analysis  

---

## 🧑‍💻 Author
**👩 Han Ni (Nisrine Haddioui)**  
🎓 Bachelor’s in Computer Science and Technology  
🏫 Changsha University of Science and Technology  

💼 Passionate about **Artificial Intelligence**, **Robotics**, and **Embedded Systems**.  
📧 **Email:** haddiouinisrine5@gmail.com  
🌐 **GitHub:** https://github.com/haddiouinisrine5-crypto

---

## 🏁 License
This project is open-source and available under the **MIT License**.

---

⭐ **If you found this project useful, please consider giving it a star on GitHub!**
