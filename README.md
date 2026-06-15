# 🤖 AI README Generator

An AI-powered README Generator built with Python, Streamlit, and Google's Gemini API. This application automatically analyzes project source code and generates professional GitHub README documentation, helping developers save time and improve project documentation quality.

---

## 🚀 Features

* Generate professional README files automatically using AI
* Analyze source code from multiple file types
* Detect project structure and functionality
* Generate sections such as:

  * Project Title
  * Description
  * Features
  * Technologies Used
  * Installation Guide
  * Usage Instructions
  * Folder Structure
  * Future Enhancements
  * Contributing Guidelines
  * License Information
* User-friendly Streamlit interface
* Download generated README files instantly

---

## 🛠️ Technologies Used

* Python
* Streamlit
* Google Gemini API
* Python Dotenv
* OS Module

---

## 📂 Project Structure

```text
AI_README_GENERATOR/
│
├── app.py
├── readme_generator.py
├── file_reader.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI_README_GENERATOR.git
cd AI_README_GENERATOR
```

### 2. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure Gemini API

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

Get your API key from Google AI Studio.

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Or:

```bash
python -m streamlit run app.py
```

---

## 📖 How It Works

1. Enter the path of a project folder.
2. The application scans supported source files.
3. Source code is sent to the Gemini AI model.
4. AI analyzes the project structure and functionality.
5. A professional README is generated automatically.
6. Download the generated README.md file.

---
<img width="638" height="196" alt="image" src="https://github.com/user-attachments/assets/11b6c495-9446-4b6b-b067-e7506af0bd5c" />
<img width="463" height="346" alt="image" src="https://github.com/user-attachments/assets/d1e62388-9a94-41ba-adf8-d38fba81cebc" />


## 📄 Supported File Types

* Python (`.py`)
* Java (`.java`)
* HTML (`.html`)
* CSS (`.css`)
* JavaScript (`.js`)
* Markdown (`.md`)
* Text (`.txt`)

---

## 🔮 Future Enhancements

* GitHub repository URL support
* ZIP file upload support
* Automatic technology stack detection
* Multiple README templates
* README quality scoring
* Project badges generation
* Multi-language README generation
* Open-source contribution suggestions

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push to your branch.
5. Open a Pull Request.

---

## 👨‍💻 Author

**Punith Sai**

Computer Science and Engineering Student
Amrita Vishwa Vidyapeetham

GitHub: https://github.com/punithsai2006
