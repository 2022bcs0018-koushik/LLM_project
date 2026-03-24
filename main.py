# main.py

import os
import re
import requests
from bs4 import BeautifulSoup
from llm import *

import markdown
import pdfkit

def extract_text_from_indiankanoon(case_title):
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
    search_url = f"https://indiankanoon.org/search/?formInput={case_title.replace(' ', '+')}+doctypes:sc"
    
    print(f"🔍 Searching Indian Kanoon for: '{case_title}'")
    try:
        response = requests.get(search_url, headers=headers)
        doc_ids = re.findall(r'/doc/(\d+)/', response.text)
        
        if not doc_ids:
            return None
            
        doc_url = f"https://indiankanoon.org/doc/{doc_ids[0]}/"
        print(f"📄 Fetching document: {doc_url}")
        doc_resp = requests.get(doc_url, headers=headers)
        
        soup = BeautifulSoup(doc_resp.text, 'html.parser')
        judgments = soup.find_all('div', class_='judgments')
        if judgments:
            return judgments[0].get_text(separator='\n', strip=True)
        return None
    except Exception as e:
        # print traceback for easy debugging
        import traceback
        traceback.print_exc()
        print(f"❌ Error scraping Indian Kanoon: {e}")
        return None

def generate_case_brief(case_title):
    from llm import normalize_case_title

    download_dir = os.path.abspath("downloads")
    os.makedirs(download_dir, exist_ok=True)
    os.makedirs("briefs", exist_ok=True)

    case_title = normalize_case_title(case_title)
    safe_title = "".join(c if c.isalnum() or c in " _-" else "_" for c in case_title)
    text_path = os.path.join(download_dir, f"{safe_title}.txt")
    brief_pdf_path = os.path.join("briefs", f"{safe_title}.pdf")

    text = ""
    # Check if we already cached the text
    if os.path.exists(text_path):
        with open(text_path, "r", encoding="utf-8") as f:
            text = f.read()
    else:
        text = extract_text_from_indiankanoon(case_title)
        if text:
            with open(text_path, "w", encoding="utf-8") as f:
                f.write(text)

    if not text or len(text) < 1000:
        return f"⚠️ Not enough extractable text found for: {case_title}"

    brief = generate_brief_from_judgment(case_title, text[:6000])
    brief = clean_llm_brief_response(brief)
    brief = format_brief_markdown(brief)

    # ✅ Save brief as properly formatted PDF using pdfkit
    try:
        html_body = markdown.markdown(brief, extensions=["fenced_code", "tables"])

        html_template = f"""
<html>
<head>
    <meta charset='UTF-8'>
    <style>
        body {{
            font-family: 'Georgia', serif;
            margin: 40px;
            line-height: 1.7;
            color: #222;
        }}
        h1, h2, h3 {{
            color: #2c3e50;
        }}
        strong {{
            font-weight: bold;
            color: #000;
        }}
        p {{
            margin-bottom: 12px;
        }}
        .watermark {{
            position: fixed;
            top: 45%;
            left: 25%;
            transform: rotate(-45deg);
            font-size: 60px;
            color: rgba(150, 150, 150, 0.2);
            z-index: 0;
            width: 100%;
            text-align: center;
            pointer-events: none;
        }}
    </style>
</head>
<body>
<div class="watermark">LEGAL RESEARCH ASSISTANT</div>
{html_body}
</body>
</html>
"""

        config = pdfkit.configuration(wkhtmltopdf=r"C:\\Program Files\\wkhtmltopdf\\bin\\wkhtmltopdf.exe")
        pdfkit.from_string(html_template, brief_pdf_path, configuration=config)
        print(f"✅ Brief PDF saved with styling: {brief_pdf_path}")
        return f"✅ Brief generated as styled PDF: {case_title}"

    except Exception as e:
        return f"❌ Failed to generate styled PDF brief: {e}"

def download_case_pdfs(case_titles):
    for title in case_titles:
        generate_case_brief(title)

if __name__ == "__main__":
    print("🚀 Testing backend execution directly...")
    
    # Example 1: Test finding case titles from a legal issue
    issue = "Fundamental rights and national security"
    print(f"\\n🔍 Searching cases for: '{issue}'")
    titles = get_case_titles(issue)
    print("Cases found:", titles)
    
    # Example 2: Test downloading and briefly summarizing the first case found
    if titles:
        print(f"\\n📄 Generating brief for the first case: '{titles[0]}'")
        result = generate_case_brief(titles[0])
        print(result)
