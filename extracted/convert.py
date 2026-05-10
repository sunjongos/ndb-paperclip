import zipfile
import xml.etree.ElementTree as ET
import os
import glob

def extract_text(docx_path):
    try:
        with zipfile.ZipFile(docx_path) as docx:
            xml_content = docx.read('word/document.xml')
            tree = ET.XML(xml_content)
            
            WORD_NAMESPACE = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
            PARA = WORD_NAMESPACE + 'p'
            TEXT = WORD_NAMESPACE + 't'
            
            paragraphs = []
            for paragraph in tree.iter(PARA):
                texts = [node.text for node in paragraph.iter(TEXT) if node.text]
                if texts:
                    paragraphs.append(''.join(texts))
            
            return '\n'.join(paragraphs)
    except Exception as e:
        return str(e)

folder = r"c:\Users\USER\OneDrive\바탕 화면\AIagent_antigravity\extracted"
for docx_file in glob.glob(os.path.join(folder, "*.docx")):
    txt_file = docx_file.replace('.docx', '.txt')
    text = extract_text(docx_file)
    with open(txt_file, 'w', encoding='utf-8') as f:
        f.write(text)
    print(f"Converted {docx_file} to txt")
