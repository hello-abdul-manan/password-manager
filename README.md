![Banner](https://github.com/user-attachments/assets/1a3e0f1e-0418-4a1c-a3eb-973dd97027e4)

# 🔐 Password Manager

A simple yet powerful Python project that allows you to securely store, manage, and retrieve login details.  
You can add website names, email IDs, and passwords, generate strong random passwords, and search saved entries — all through an intuitive graphical interface.

## ✨ Features
- **Add Entries** – Store website name, email ID, and password.  
- **Save Data** – Data is stored in a well-structured JSON file.  
- **Generate Passwords** – Create strong random passwords with one click.  
- **Search Functionality** – Retrieve saved email and password by entering a website name.  
- **Validation & Error Handling** –  
  - Confirmation dialogs before saving data  
  - Alerts for empty fields  
  - Error message if searched website does not exist

## 🛠️ Technologies Used
- **Language:** Python  
- **GUI Library:** Tkinter 
- **Modules:** `random`, `json`, `messagebox`, `pyperclip`

## 🖼️ Demo Screenshot
<p align="center">
  <img src="https://github.com/user-attachments/assets/2af1b83d-b069-451f-bbd0-ba326e55a0b1" width="500" alt="Demo">
</p>

## 🚀 Getting Started

Follow these steps to set up and run the project on your system:

### Prerequisites
- Python 3.8+ installed on your machine  
- `pip` package manager available  

### Installation
```bash
# Step 1: Clone the repository
git clone https://github.com/hello-abdul-manan/password-manager.git

# Step 2: Navigate into the project directory
cd password-manager

# Step 3: (Optional but recommended) Create a virtual environment
python -m venv venv

# Activate virtual environment:
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Step 4: Install required dependencies
pip install -r requirements.txt

# Step 5: Navigate to main file
cd src

# Step 6: Run the program
python main.py
```

## 🗂️ Sample Data Format

The program saves all password entries in a `data.json` file in the following format:

```json
{
    "example.com": {
        "email": "user@example.com",
        "password": "securepassword123"
    },
    "another-website": {
        "email": "myemail@test.com",
        "password": "randomP@ss!"
    }
}
```
## 👤 Author  

**Abdul Manan Maqsood**  
- [GitHub](https://github.com/hello-abdul-manan)  
- [LinkedIn](https://www.linkedin.com/in/helloabdulmanan/) 

---

## 📜 License  

This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for details.

---