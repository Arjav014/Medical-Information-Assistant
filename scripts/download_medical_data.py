import os
import re
import html
import requests
import xml.etree.ElementTree as ET

# Define mapping from folder categories to search terms
CATEGORIES = {
    "symptoms": [
        "Fever",
        "Cough",
        "Headache",
        "Chest pain",
        "Dizziness",
        "Vomiting",
        "Nausea",
        "Sore throat",
        "Runny nose",
        "Shortness of breath",
        "Fatigue",
        "Body aches",
        "Chills",
        "Diarrhea",
        "Constipation",
        "Abdominal pain",
        "Back pain",
        "Joint pain",
        "Muscle pain",
        "Skin rash",
        "Itching",
        "Swelling",
        "Loss of appetite",
        "Weight loss",
        "Weight gain",
        "Blurred vision",
        "Ear pain",
        "Toothache",
        "Frequent urination",
        "Painful urination"
    ],

    "diseases": [
        "Diabetes",
        "Hypertension",
        "Influenza",
        "COVID-19",
        "Asthma",
        "Migraine",
        "Common cold",
        "Pneumonia",
        "Bronchitis",
        "Tuberculosis",
        "Sinusitis",
        "Gastroenteritis",
        "Food poisoning",
        "Dengue fever",
        "Malaria",
        "Typhoid fever",
        "Chickenpox",
        "Measles",
        "Urinary tract infection",
        "Kidney stones",
        "Acid reflux (GERD)",
        "Peptic ulcer",
        "Arthritis",
        "Anemia",
        "Hypothyroidism",
        "Hyperthyroidism",
        "Eczema",
        "Psoriasis",
        "Depression",
        "Anxiety disorder"
    ],

    "medicines": [
        "Ibuprofen",
        "Acetaminophen",
        "Aspirin",
        "Metformin",
        "Insulin",
        "Amoxicillin",
        "Azithromycin",
        "Cetirizine",
        "Loratadine",
        "Omeprazole",
        "Pantoprazole",
        "Salbutamol",
        "Vitamin D",
        "Iron supplements",
        "Calcium supplements",
        "ORS (Oral Rehydration Salts)",
        "Paracetamol",
        "Diclofenac",
        "Naproxen",
        "Antacids"
    ],

    "first_aid": [
        "Burns",
        "Bleeding",
        "Snake bites",
        "Fractures",
        "Heat illness",
        "Cuts and wounds",
        "Nosebleeds",
        "Sprains",
        "Strains",
        "Choking",
        "CPR basics",
        "Electric shock",
        "Animal bites",
        "Insect stings",
        "Poisoning",
        "Fainting",
        "Seizures",
        "Eye injuries",
        "Head injuries",
        "Hypothermia"
    ],

    "guidelines": [
        "Healthy eating",
        "Exercise",
        "Sleep",
        "Stress management",
        "Hydration",
        "Weight management",
        "Mental well-being",
        "Smoking cessation",
        "Alcohol consumption",
        "Vaccination",
        "Hand hygiene",
        "Oral hygiene",
        "Heart health",
        "Blood pressure management",
        "Diabetes management",
        "Pregnancy care",
        "Child nutrition",
        "Healthy aging",
        "Screen time and eye health",
        "Preventive health checkups"
    ]
}

BASE_DATA_DIR = "data"

def clean_html_to_markdown(html_text):
    # Unescape HTML entities
    text = html.unescape(html_text)
    
    # Remove search term highlighting
    text = re.sub(r'<span class="qt\d+">([^<]*)</span>', r'\1', text)
    text = re.sub(r'</span>', '', text)
    text = re.sub(r'<span[^>]*>', '', text)
    
    # Format list elements
    text = re.sub(r'<li>\s*', r'\n- ', text)
    text = re.sub(r'</li>\s*', r'', text)
    text = re.sub(r'<ul>\s*', r'\n', text)
    text = re.sub(r'</ul>\s*', r'\n', text)
    
    # Replace paragraphs
    text = re.sub(r'<p>\s*', r'\n\n', text)
    text = re.sub(r'</p>\s*', r'\n\n', text)
    
    # Strip any other tags (e.g. <a>, <strong>) but keep their content
    text = re.sub(r'<[^>]+>', '', text)
    
    # Format headers
    lines = text.split('\n')
    formatted_lines = []
    
    # Common header indicators
    header_regexes = [
        r'^What is.*',
        r'^How to.*',
        r'^Symptoms of.*',
        r'^Treatment for.*',
        r'^Causes of.*',
        r'^Who is at risk.*',
        r'^When to see.*',
        r'^Prevention.*'
    ]
    
    for line in lines:
        line = line.strip()
        if not line:
            formatted_lines.append("")
            continue
        
        is_header = False
        if len(line) < 80:
            if line.endswith('?') or line.endswith(':'):
                is_header = True
            else:
                for reg in header_regexes:
                    if re.match(reg, line, re.IGNORECASE):
                        is_header = True
                        break
                if line.lower() in ['overview', 'symptoms', 'treatment', 'causes', 'prevention', 'diagnosis', 
                                    'when to contact a medical professional', 'alternative names', 'first aid',
                                    'self-care', 'medicines']:
                    is_header = True
        
        if is_header:
            # Strip trailing colon if present for clean headers
            clean_hdr = line[:-1] if line.endswith(':') else line
            formatted_lines.append(f"\n## {clean_hdr}\n")
        else:
            formatted_lines.append(line)
            
    result = "\n".join(formatted_lines)
    # Normalize spacing and consecutive newlines
    result = re.sub(r'\n{3,}', '\n\n', result)
    return result.strip()

def download_topic(category, term):
    category_dir = os.path.join(BASE_DATA_DIR, category)
    os.makedirs(category_dir, exist_ok=True)
    
    url = "https://wsearch.nlm.nih.gov/ws/query"
    params = {
        "db": "healthTopics",
        "term": term
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        if response.status_code != 200:
            print(f"Error fetching '{term}' (Status: {response.status_code})")
            return False
            
        root = ET.fromstring(response.text)
        
        # Find all documents in the search result
        documents = root.findall(".//document")
        if not documents:
            print(f"No documents found for '{term}'")
            return False
            
        for doc in documents:
            title_el = doc.find("./content[@name='title']")
            summary_el = doc.find("./content[@name='FullSummary']")
            
            title = ""
            if title_el is not None and title_el.text:
                title = re.sub(r'<[^>]+>', '', html.unescape(title_el.text))
            
            if summary_el is not None and summary_el.text:
                summary_html = summary_el.text
                markdown_body = clean_html_to_markdown(summary_html)
                
                # Compose markdown content
                doc_url = doc.attrib.get('url', 'https://medlineplus.gov')
                md_content = f"# {title}\n\n"
                md_content += f"**Source:** [MedlinePlus]({doc_url})\n\n"
                md_content += markdown_body
                
                # Standardize filename
                safe_name = term.lower().replace(" ", "_")
                # Fix some common term mapping names
                if safe_name == "heat_illness":
                    safe_name = "heat_stroke"
                elif safe_name == "exercise":
                    safe_name = "physical_activity"
                elif safe_name == "healthy_eating":
                    safe_name = "healthy_diet"
                    
                filepath = os.path.join(category_dir, f"{safe_name}.md")
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(md_content)
                print(f"[{category.upper()}] Successfully saved: {filepath}")
                return True
                
        print(f"Could not find a document with FullSummary for '{term}'")
        return False
        
    except Exception as e:
        print(f"Exception while retrieving '{term}': {e}")
        return False

def main():
    print("Starting Medical Data Downloader...")
    total_downloaded = 0
    total_attempted = 0
    
    for category, terms in CATEGORIES.items():
        print(f"\nProcessing category: {category.upper()}")
        for term in terms:
            total_attempted += 1
            success = download_topic(category, term)
            if success:
                total_downloaded += 1
                
    print(f"\nCompleted. Downloaded {total_downloaded}/{total_attempted} topics successfully.")

if __name__ == "__main__":
    main()
