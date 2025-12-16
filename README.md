# Varzesh3 Surveillance

A simple Python-based surveillance scraper that monitors **Varzesh3** sports news pages, collects article links, downloads featured images, and gracefully handles broken or failed links.

This project is designed for learning, monitoring, and automation purposes.

---

## 🚀 Features

- Scrapes latest sports article links from **varzesh3.com**
- Extracts featured images from each article
- Downloads and saves images locally
- Tracks:
  - Successful downloads
  - Broken or inaccessible links
- Basic error handling to prevent crashes
- Lightweight and dependency-minimal

---

## 🗂 Project Structure

```
varzesh3-surveillance/
│
├── images/              # Downloaded images
├── main.py              # Main surveillance script
├── requirements.txt     # Project dependencies
├── links.txt            # Extracted article links
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

1. **Clone the repository**
```bash
git clone https://github.com/your-username/varzesh3-surveillance.git
cd varzesh3-surveillance
```

2. **Create a virtual environment (recommended)**
```bash
python -m venv venv
source venv/bin/activate  # Linux / macOS
venv\Scripts\activate   # Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the main script:

```bash
python main.py
```

The script will:
1. Fetch the homepage of Varzesh3
2. Extract article links
3. Visit each link
4. Download the main image into the `images/` directory
5. Log successful and failed downloads

---

## 🛑 Notes & Limitations

- The scraper relies on **XPath**, so changes in Varzesh3 HTML structure may break it.
- This project is intended for **educational and personal use**.
- Be respectful of target website resources and usage policies.

---

## 🧠 Future Improvements

- Async requests for better performance
- Retry mechanism for failed downloads
- Logging system instead of print statements
- Config file for paths and URLs
- Docker support

---

## 📄 License

This project is licensed under the MIT License.

---

## 👤 Author

Developed by **Soroush Sohrabi**  
Feel free to fork, improve, and contribute.
