# -*- coding: utf-8 -*-
import pdfplumber

with pdfplumber.open("AM-Attendance Module – Functional Overview-261026-053409.pdf") as pdf:
    print(f"Total pages: {len(pdf.pages)}")
    for i in range(min(5, len(pdf.pages))):
        print(f"=== PAGE {i+1} ===")
        text = pdf.pages[i].extract_text()
        if text:
            print(text[:400])
