# 🏛️ CaseTextFinder

A Python tool for Indian legal researchers to **automatically retrieve Supreme Court cases** and **generate beautifully formatted Case Briefs (PDFs)** based on a natural language description of a legal issue.

---

## 🚀 Features

- 🧠 **AI-Powered Search**: Uses Google Gemini to identify relevant Supreme Court case titles from a plain English legal issue.
- ⚡ **Lightning Fast Scraping**: Scrapes **Indian Kanoon** directly using `BeautifulSoup` to safely and instantly extract judgment text (completely bypassing fragile browser automation).
- 📜 **AI Case Briefs**: Automatically reads the judgment text and uses Gemini to summarize the facts, issues, observations, and final verdict into a structured Case Brief.
- 🖨️ **PDF Generation**: Converts the AI's markdown summary into a cleanly styled, watermarked PDF document.
- 🖥️ **Web Interface**: Includes a user-friendly web interface built with `Streamlit`.

---

## 🛠️ Installation

### 1. System Requirements (IMPORTANT)
To generate the final PDF briefs, this application requires a standalone system tool called `wkhtmltopdf`. 
*(Note: Because this is a system-level executable and not a Python package, it **cannot** be put in `requirements.txt`.)*

**On Windows:**
1. Download the installer from the official website: [wkhtmltopdf.org](https://wkhtmltopdf.org/downloads.html) (Or install via `winget install wkhtmltopdf`)
2. Run the installer and ensure it installs to the default location: `C:\Program Files\wkhtmltopdf\`
3. The app is hardcoded to look for the executable at `C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe`.

### 2. Python Setup
Clone the repository and install the Python dependencies:

```bash
# Create a virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

# Install Python packages
pip install -r requirements.txt
```

### 3. API Keys
Create a `.env` file in the root folder with your Google AI Studio API key (for Gemini):

```env
GEMINI_API_KEY=your_google_ai_studio_api_key_here
LLM_MODEL=gemini-2.5-flash
```

---

## ▶️ Usage

### Web Interface (Recommended)
Launch the interactive web UI using Streamlit:
```bash
streamlit run frontend.py
```
1. Enter your legal issue in plain English.
2. The app will suggest the most relevant cases.
3. Select cases to summarize and click "Generate Case Briefs".
4. Check your `/briefs` folder for the final PDFs!

### Backend / CLI Mode
You can also run the pipeline purely from the terminal to watch the execution trace:
```bash
python main.py
```

---

## 📂 Project Structure

```text
CaseTextFinder/
├── frontend.py           # Streamlit Web UI
├── main.py               # Core logic for scraping and PDF generation
├── llm.py                # Google Gemini AI functions (titles + summaries)
├── .env                  # API keys and model config
├── requirements.txt      # Python dependencies
├── downloads/            # Raw scraped text cache
├── briefs/               # The final formatted PDF Case Briefs
```

---

## 🙏 Acknowledgments

- [Google AI Studio (Gemini)](https://aistudio.google.com/)
- [Indian Kanoon](https://indiankanoon.org/)
- [Streamlit](https://streamlit.io/)
- [wkhtmltopdf](https://wkhtmltopdf.org/)

> Made with ❤️ to make legal research easier.
