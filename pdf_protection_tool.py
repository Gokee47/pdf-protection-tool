import PyPDF2
import sys


def create_password_protected_pdf(input_pdf, output_pdf, password):

    try:
        with open(input_pdf, "rb") as pdf_file:

            reader = PyPDF2.PdfReader(pdf_file)

            if reader.is_encrypted:
                print("❌ This PDF is already protected!")
                return

            writer = PyPDF2.PdfWriter()

            for page in reader.pages:
                writer.add_page(page)

            writer.encrypt(password)

            with open(output_pdf, "wb") as output_file:
                writer.write(output_file)

        print("✅ PDF Protected Successfully!")
        print("File:", output_pdf)

    except FileNotFoundError:
        print("❌ File not found. Check name.")

    except PyPDF2.errors.PdfReadError:
        print("❌ Invalid / Corrupted PDF file!")

    except Exception as e:
        print("❌ Error:", e)


def main():

    print("=== PDF Protection Tool ===")

    input_pdf = input("Enter input PDF name: ")
    output_pdf = input("Enter output PDF name: ")
    password = input("Enter password: ")

    create_password_protected_pdf(input_pdf, output_pdf, password)


if __name__ == "__main__":
    main()
