from pypdf import PdfReader, PdfWriter
import os

def pdf_decryptor():

    input_pdf = r"C:\Users\sakth\OneDrive\Desktop\project\protected.pdf"
    output_pdf = r"C:\Users\sakth\OneDrive\Desktop\project\decrypted.pdf"
    password = "12345"

    if not os.path.exists(input_pdf):
        print("❌ Input PDF not found. Check the path.")
        return

    reader = PdfReader(input_pdf)

    # Check encryption
    if reader.is_encrypted:
        if not reader.decrypt(password):
            print("❌ Incorrect password. Decryption failed.")
            return
    else:
        print("ℹ️ PDF is not encrypted.")

    writer = PdfWriter()


    for page in reader.pages:
        writer.add_page(page)


    with open(output_pdf, "wb") as f:
        writer.write(f)

    print("✅ PDF decrypted successfully")
    print(f"📄 Output file: {output_pdf}")


pdf_decryptor()