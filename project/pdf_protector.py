from pypdf import PdfReader, PdfWriter
import os

def protect_pdf():

    input_pdf = "C:/Users/sakth/OneDrive/Desktop/project/sample_pdf.pdf"
    output_pdf = "C:/Users/sakth/OneDrive/Desktop/project/protected.pdf"
    password = "12345"


    try:

        if not os.path.exists(input_pdf):
            print(f"❌ Error: '{input_pdf}' not found.")
            return

        reader = PdfReader(input_pdf)
        writer = PdfWriter()


        for page in reader.pages:
            writer.add_page(page)


        writer.encrypt(password)


        with open(output_pdf, "wb") as file:
            writer.write(file)

        print(f"✅ PDF protected successfully!")
        print(f"📄 Output File: {output_pdf}")
        print(f"🔑 Password: {password}")

    except Exception as e:
        print(f"❌ An error occurred: {e}")


protect_pdf()

