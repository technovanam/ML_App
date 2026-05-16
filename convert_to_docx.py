"""
Convert Markdown Documentation to DOCX format
Combines all markdown files into a single professional Word document
"""

import os
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Pt, RGBColor, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
except ImportError:
    print("Installing python-docx...")
    os.system("pip install python-docx")
    from docx import Document
    from docx.shared import Pt, RGBColor, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement

# Base directory
BASE_DIR = Path(__file__).parent

# Files to include (in order)
DOC_FILES = [
    "00_START_HERE.md",
    "QUICKSTART.md",
    "README.md",
    "DEPLOYMENT.md",
    "MODEL_DETAILS.md",
    "ARCHITECTURE.md",
]

def add_heading_with_spacing(doc, text, level=1):
    """Add a heading with proper spacing"""
    para = doc.add_heading(text, level=level)
    para.paragraph_format.space_before = Pt(12)
    para.paragraph_format.space_after = Pt(12)
    return para

def add_code_block(doc, code_text):
    """Add a code block with monospace formatting"""
    para = doc.add_paragraph()
    para.style = 'Normal'
    
    # Set background color for code blocks
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), 'E7E6E6')
    para._element.get_or_add_pPr().append(shading_elm)
    
    run = para.add_run(code_text)
    run.font.name = 'Courier New'
    run.font.size = Pt(9)
    
    return para

def markdown_to_docx():
    """Convert markdown files to DOCX"""
    
    # Create document
    doc = Document()
    
    # Add title page
    title = doc.add_heading('AI Health & Nutrition Advisor', level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_paragraph('Complete Documentation Package')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle_format = subtitle.runs[0]
    subtitle_format.font.size = Pt(18)
    subtitle_format.font.color.rgb = RGBColor(70, 130, 180)
    
    doc.add_paragraph()
    
    info = doc.add_paragraph('Version: 1.0.0\nUpdated: February 24, 2026\nStatus: ✅ Production Ready\nDeployment: Render.com')
    info.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Page break
    doc.add_page_break()
    
    # Add table of contents section
    add_heading_with_spacing(doc, 'Table of Contents', level=1)
    
    for md_file in DOC_FILES:
        file_path = BASE_DIR / md_file
        if file_path.exists():
            with open(file_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                # Extract first heading as TOC entry
                for line in lines[:20]:
                    if line.startswith('# '):
                        title = line.replace('# ', '').strip()
                        doc.add_paragraph(f'{md_file.replace(".md", "")} - {title}', style='List Bullet')
                        break
    
    # Page break before content
    doc.add_page_break()
    
    # Process each markdown file
    for md_file in DOC_FILES:
        file_path = BASE_DIR / md_file
        
        if not file_path.exists():
            print(f"⚠️  {md_file} not found, skipping...")
            continue
        
        print(f"Processing: {md_file}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Parse markdown and add to document
        lines = content.split('\n')
        in_code_block = False
        code_buffer = []
        
        for line in lines:
            # Handle code blocks
            if line.startswith('```'):
                if in_code_block:
                    # End code block
                    code_text = '\n'.join(code_buffer)
                    add_code_block(doc, code_text)
                    code_buffer = []
                    in_code_block = False
                else:
                    # Start code block
                    in_code_block = True
                continue
            
            if in_code_block:
                code_buffer.append(line)
                continue
            
            # Handle headings
            if line.startswith('# '):
                add_heading_with_spacing(doc, line.replace('# ', '').strip(), level=1)
            elif line.startswith('## '):
                add_heading_with_spacing(doc, line.replace('## ', '').strip(), level=2)
            elif line.startswith('### '):
                add_heading_with_spacing(doc, line.replace('### ', '').strip(), level=3)
            elif line.startswith('#### '):
                add_heading_with_spacing(doc, line.replace('#### ', '').strip(), level=4)
            
            # Handle bold and italic
            elif line.strip().startswith('|') and '|' in line:
                # This is a table row, add as paragraph for now
                doc.add_paragraph(line)
            
            # Handle bullets
            elif line.startswith('- '):
                doc.add_paragraph(line[2:].strip(), style='List Bullet')
            elif line.startswith('* '):
                doc.add_paragraph(line[2:].strip(), style='List Bullet')
            
            # Handle numbered lists
            elif any(line.startswith(f'{i}. ') for i in range(1, 10)):
                # Extract number and text
                for i in range(1, 10):
                    if line.startswith(f'{i}. '):
                        doc.add_paragraph(line[3:].strip(), style='List Number')
                        break
            
            # Handle empty lines
            elif line.strip() == '':
                doc.add_paragraph()
            
            # Regular paragraph
            else:
                if line.strip():
                    doc.add_paragraph(line.strip())
        
        # Page break between sections
        doc.add_page_break()
    
    # Save document
    output_path = BASE_DIR / 'Health_Nutrition_AI_Documentation.docx'
    doc.save(output_path)
    
    print(f"\n✅ Documentation saved to: {output_path}")
    print(f"📊 File size: {os.path.getsize(output_path) / 1024 / 1024:.2f} MB")
    
    return output_path

if __name__ == '__main__':
    try:
        markdown_to_docx()
        print("\n🎉 Done! Open the .docx file in Microsoft Word or Google Docs")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
