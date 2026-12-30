import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

def set_cell_background(cell, fill_hex):
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=140, bottom=140, left=200, right=200):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def remove_table_borders(table):
    tblPr = table._element.xpath('w:tblPr')
    if tblPr:
        borders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="none"/>'
            f'<w:bottom w:val="none"/>'
            f'<w:left w:val="none"/>'
            f'<w:right w:val="none"/>'
            f'<w:insideH w:val="none"/>'
            f'<w:insideV w:val="none"/>'
            f'</w:tblBorders>'
        )
        tblPr[0].append(borders)

def build_resume():
    doc = docx.Document()
    
    # Page setup - 0.4 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.4)
        section.bottom_margin = Inches(0.4)
        section.left_margin = Inches(0.4)
        section.right_margin = Inches(0.4)
        section.page_width = Inches(8.5)
        section.page_height = Inches(11.0)
        
    # Table layout: 2 columns
    # Col 1: Left sidebar (~2.8 inches)
    # Col 2: Right main content (~4.9 inches)
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    remove_table_borders(table)
    
    row = table.rows[0]
    left_cell = row.cells[0]
    right_cell = row.cells[1]
    
    left_cell.width = Inches(2.7)
    right_cell.width = Inches(5.0)
    
    # Left column background #F5EFE6 (soft beige/cream as in image)
    set_cell_background(left_cell, "F5EFE6")
    set_cell_margins(left_cell, top=260, bottom=260, left=240, right=200)
    set_cell_margins(right_cell, top=260, bottom=260, left=260, right=140)
    
    # Colors
    c_dark = RGBColor(0x22, 0x22, 0x22)
    c_muted = RGBColor(0x66, 0x66, 0x66)
    c_charcoal = RGBColor(0x33, 0x33, 0x33)
    c_primary = RGBColor(0x1F, 0x29, 0x37)

    # -------------------- LEFT COLUMN CONTENT --------------------
    # Summary Heading
    p = left_cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run("Summary")
    r.font.name = "Georgia"
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = c_dark

    p = left_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(14)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(
        "Dedicated Full-Stack Web Developer and IT Systems Administrator pursuing a Bachelor's degree in Computer Science at Western University. "
        "Experienced in building resilient web and mobile applications alongside managing enterprise servers, networks, CCTV systems, and technical support."
    )
    r.font.name = "Calibri"
    r.font.size = Pt(9.5)
    r.font.color.rgb = c_charcoal

    # Contact Details Heading
    p = left_cell.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run("Contact Details")
    r.font.name = "Georgia"
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = c_dark

    contacts = [
        ("✉  ", "thavireaksok@gmail.com"),
        ("📱  ", "097 631 1421 / 099 996 470"),
        ("📍  ", "Sangkat Kork Roka, Khan Prek Pnov, Phnom Penh"),
        ("🌐  ", "sokthavireak.github.io/Sok-Thavireak")
    ]
    for icon, text in contacts:
        p = left_cell.add_paragraph()
        p.paragraph_format.space_after = Pt(5)
        p.paragraph_format.line_spacing = 1.1
        r_icon = p.add_run(icon)
        r_icon.font.name = "Segoe UI Symbol"
        r_icon.font.size = Pt(9)
        r_icon.font.color.rgb = c_muted
        
        r_txt = p.add_run(text)
        r_txt.font.name = "Calibri"
        r_txt.font.size = Pt(9.5)
        r_txt.font.color.rgb = c_charcoal

    # Education Heading
    p = left_cell.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run("Education")
    r.font.name = "Georgia"
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = c_dark

    # Degree 1
    p = left_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("Bachelor of Computer Science")
    r.font.name = "Calibri"
    r.font.size = Pt(10)
    r.font.bold = True
    r.font.color.rgb = c_dark

    p = left_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run("Western University, Phnom Penh")
    r.font.name = "Calibri"
    r.font.size = Pt(9)
    r.font.color.rgb = c_muted

    p = left_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(9)
    r = p.add_run("Sophomore (Present)")
    r.font.name = "Calibri"
    r.font.size = Pt(9)
    r.font.color.rgb = c_muted

    # Bootcamp
    p = left_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("Full-Stack Web Development Bootcamp")
    r.font.name = "Calibri"
    r.font.size = Pt(10)
    r.font.bold = True
    r.font.color.rgb = c_dark

    p = left_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run("Udemy (Dr. Angela Yu — 62 hrs)")
    r.font.name = "Calibri"
    r.font.size = Pt(9)
    r.font.color.rgb = c_muted

    p = left_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(9)
    r = p.add_run("March 2026")
    r.font.name = "Calibri"
    r.font.size = Pt(9)
    r.font.color.rgb = c_muted

    # English & Flutter
    p = left_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("English Program (Level 6) & Flutter")
    r.font.name = "Calibri"
    r.font.size = Pt(10)
    r.font.bold = True
    r.font.color.rgb = c_dark

    p = left_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run("CAM-ASEAN & Udemy")
    r.font.name = "Calibri"
    r.font.size = Pt(9)
    r.font.color.rgb = c_muted

    p = left_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(9)
    r = p.add_run("Present")
    r.font.name = "Calibri"
    r.font.size = Pt(9)
    r.font.color.rgb = c_muted

    # High School Diploma
    p = left_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("High School Diploma")
    r.font.name = "Calibri"
    r.font.size = Pt(10)
    r.font.bold = True
    r.font.color.rgb = c_dark

    p = left_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run("Cheasim Chhukva High School")
    r.font.name = "Calibri"
    r.font.size = Pt(9)
    r.font.color.rgb = c_muted

    p = left_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("2022 - 2023")
    r.font.name = "Calibri"
    r.font.size = Pt(9)
    r.font.color.rgb = c_muted


    # -------------------- RIGHT COLUMN CONTENT --------------------
    # Name
    p = right_cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run("Sok Thavireak")
    r.font.name = "Georgia"
    r.font.size = Pt(24)
    r.font.bold = True
    r.font.color.rgb = c_primary

    # Title Subheading
    p = right_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("Full-Stack Web Developer & IT Administrator")
    r.font.name = "Calibri"
    r.font.size = Pt(12)
    r.font.color.rgb = c_muted

    # SKILLS Heading
    p = right_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run("SKILLS")
    r.font.name = "Georgia"
    r.font.size = Pt(12.5)
    r.font.bold = True
    r.font.color.rgb = c_dark

    skills_data = [
        ("• Programming Languages: ", "JavaScript, TypeScript, Dart, SQL, HTML, CSS"),
        ("• Frontend Development: ", "React, Flutter, Tailwind CSS"),
        ("• Backend Development: ", "Node.js, Express, NestJS\nDatabase: PostgreSQL, Supabase, MySQL, Docker"),
        ("• Deployment & Administration: ", "Windows Server Administration, Local & Hosting Server, cPanel, Networking, CCTV (DVR/NVR)\nHostinger, Render, Vercel, Cloud\nEnvironment variables, CDN, Analytics, Runtime logs, Git, GitHub"),
        ("• Design: ", "UX/UI, Figma, PhotoShop, Vegas pro, Capcut"),
        ("• Soft Skill: ", "Teamwork, Adaptability, Problem solving, Commitment, Accountability, Creativity, Sales, Marketing")
    ]

    for label, desc in skills_data:
        p = right_cell.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        r_lbl = p.add_run(label)
        r_lbl.font.name = "Calibri"
        r_lbl.font.size = Pt(9.5)
        r_lbl.font.bold = True
        r_lbl.font.color.rgb = c_dark

        r_val = p.add_run(desc)
        r_val.font.name = "Calibri"
        r_val.font.size = Pt(9.5)
        r_val.font.color.rgb = c_charcoal

    # Work Experience Heading
    p = right_cell.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run("Work Experience")
    r.font.name = "Georgia"
    r.font.size = Pt(12.5)
    r.font.bold = True
    r.font.color.rgb = c_dark

    # Experience 1
    p = right_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run("IT Administrator, AetherFlow Global Customs Clearance Services Co., Ltd.")
    r.font.name = "Calibri"
    r.font.size = Pt(10)
    r.font.bold = True
    r.font.color.rgb = c_dark

    p = right_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run("Jul 2025 - Present (1 Year)")
    r.font.name = "Calibri"
    r.font.size = Pt(9)
    r.font.color.rgb = c_muted

    bullet1 = [
        "Administer local and hosting servers, Windows Server environments, cPanel, enterprise networking protocols, and IT infrastructure.",
        "Perform hardware/software troubleshooting, patch management, CCTV/DVR/NVR configuration, and remote user support."
    ]
    for b in bullet1:
        p = right_cell.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.18)
        p.paragraph_format.space_after = Pt(2.5)
        p.paragraph_format.line_spacing = 1.15
        r_dot = p.add_run("•  ")
        r_dot.font.name = "Calibri"
        r_dot.font.size = Pt(9)
        r_dot.font.bold = True
        r_txt = p.add_run(b)
        r_txt.font.name = "Calibri"
        r_txt.font.size = Pt(9.5)
        r_txt.font.color.rgb = c_charcoal

    # Experience 2
    p = right_cell.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run("Full-Stack Web Developer, Portfolio & Web Projects")
    r.font.name = "Calibri"
    r.font.size = Pt(10)
    r.font.bold = True
    r.font.color.rgb = c_dark

    p = right_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run("2024 - Present (sokthavireak.github.io/Sok-Thavireak)")
    r.font.name = "Calibri"
    r.font.size = Pt(9)
    r.font.color.rgb = c_muted

    bullet2 = [
        "Engineered full-stack web applications and RESTful APIs using React, Node.js, Express, NestJS, PostgreSQL, Supabase, and Docker.",
        "Deployed applications on Hostinger, Render, and Vercel with custom environment variables, CDN, analytics, and runtime logs."
    ]
    for b in bullet2:
        p = right_cell.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.18)
        p.paragraph_format.space_after = Pt(2.5)
        p.paragraph_format.line_spacing = 1.15
        r_dot = p.add_run("•  ")
        r_dot.font.name = "Calibri"
        r_dot.font.size = Pt(9)
        r_dot.font.bold = True
        r_txt = p.add_run(b)
        r_txt.font.name = "Calibri"
        r_txt.font.size = Pt(9.5)
        r_txt.font.color.rgb = c_charcoal

    # Experience 3
    p = right_cell.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run("IT Officer, SFL International School")
    r.font.name = "Calibri"
    r.font.size = Pt(10)
    r.font.bold = True
    r.font.color.rgb = c_dark

    p = right_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run("Jul 2024 - Jul 2025")
    r.font.name = "Calibri"
    r.font.size = Pt(9)
    r.font.color.rgb = c_muted

    bullet3 = [
        "Maintained school computer labs, network connectivity, and provided technical support, graphic design (Photoshop), and video editing."
    ]
    for b in bullet3:
        p = right_cell.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.18)
        p.paragraph_format.space_after = Pt(2.5)
        p.paragraph_format.line_spacing = 1.15
        r_dot = p.add_run("•  ")
        r_dot.font.name = "Calibri"
        r_dot.font.size = Pt(9)
        r_dot.font.bold = True
        r_txt = p.add_run(b)
        r_txt.font.name = "Calibri"
        r_txt.font.size = Pt(9.5)
        r_txt.font.color.rgb = c_charcoal

    # Experience 4
    p = right_cell.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run("Barista, Amazon Café")
    r.font.name = "Calibri"
    r.font.size = Pt(10)
    r.font.bold = True
    r.font.color.rgb = c_dark

    p = right_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run("Jan 2023 - Jul 2024")
    r.font.name = "Calibri"
    r.font.size = Pt(9)
    r.font.color.rgb = c_muted

    bullet4 = [
        "Collaborated in a fast-paced team environment, managing time under pressure and resolving customer inquiries effectively."
    ]
    for b in bullet4:
        p = right_cell.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.18)
        p.paragraph_format.space_after = Pt(2.5)
        p.paragraph_format.line_spacing = 1.15
        r_dot = p.add_run("•  ")
        r_dot.font.name = "Calibri"
        r_dot.font.size = Pt(9)
        r_dot.font.bold = True
        r_txt = p.add_run(b)
        r_txt.font.name = "Calibri"
        r_txt.font.size = Pt(9.5)
        r_txt.font.color.rgb = c_charcoal

    out_path = r"c:\Users\SOK THAVIREAK\Desktop\portfolio\Sok_Thavireak_Resume.docx"
    doc.save(out_path)
    print(f"Document successfully saved to {out_path}")

if __name__ == "__main__":
    build_resume()
