import os
import PyPDF2

class FinancialDocumentTool:
    @staticmethod
    def read_data_tool(file_path: str):
        # Ensure the file exists before attempting to read
        if not os.path.exists(file_path):
            return f"Error: File '{file_path}' not found."

        extracted_text = ""
        try:
            with open(file_path, 'rb') as pdf_file:
                pdf_reader = PyPDF2.PdfReader(pdf_file)
                for page in pdf_reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        extracted_text += page_text + "\n"
            return extracted_text
        except Exception as e:
            return f"An error occurred while reading the PDF: {str(e)}"