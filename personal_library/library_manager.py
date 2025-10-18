import os
import docx
from fpdf import FPDF

LIBRARY_PATH = "library"

def add_document(docx_path):
    """
    Extracts text from a .docx file and saves it as a .txt file in the library.

    Args:
        docx_path (str): The path to the .docx file.

    Returns:
        str: The path to the newly created .txt file, or None if an error occurs.
    """
    if not os.path.exists(docx_path) or not docx_path.endswith('.docx'):
        print(f"Error: File not found or is not a .docx file: {docx_path}")
        return None

    try:
        # Ensure the library directory exists
        if not os.path.exists(LIBRARY_PATH):
            os.makedirs(LIBRARY_PATH)

        # Extract text from the docx file
        doc = docx.Document(docx_path)
        full_text = [para.text for para in doc.paragraphs]
        text_content = '\n'.join(full_text)

        # Create the new filename
        base_name = os.path.basename(docx_path)
        file_name_without_ext = os.path.splitext(base_name)[0]
        txt_filename = f"{file_name_without_ext}.txt"
        txt_filepath = os.path.join(LIBRARY_PATH, txt_filename)

        # Save the text to the new file
        with open(txt_filepath, 'w', encoding='utf-8') as f:
            f.write(text_content)

        print(f"Successfully added '{base_name}' to the library as '{txt_filename}'.")
        return txt_filepath

    except Exception as e:
        print(f"An error occurred while processing {docx_path}: {e}")
        return None

def search_documents(query):
    """
    Searches for a query in all text documents in the library.

    Args:
        query (str): The text to search for.

    Returns:
        dict: A dictionary where keys are filenames and values are lists of
              paragraphs containing the query.
    """
    results = {}
    if not os.path.exists(LIBRARY_PATH):
        print("Library directory not found.")
        return results

    query = query.lower()  # Case-insensitive search

    for filename in os.listdir(LIBRARY_PATH):
        if filename.endswith(".txt"):
            filepath = os.path.join(LIBRARY_PATH, filename)
            found_paragraphs = []
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    # Read paragraphs (assuming paragraphs are separated by newlines)
                    for paragraph in f:
                        if query in paragraph.lower():
                            found_paragraphs.append(paragraph.strip())

                if found_paragraphs:
                    results[filename] = found_paragraphs
            except Exception as e:
                print(f"Could not read file {filename}: {e}")

    return results


# Helper function for PDF export to handle Persian text
def _get_display_text(text):
    import arabic_reshaper
    from bidi.algorithm import get_display
    reshaped_text = arabic_reshaper.reshape(text)
    return get_display(reshaped_text)

def export_to_pdf(content, output_pdf_path):
    """
    Exports the given text content to a PDF file with support for Persian.

    Args:
        content (str or list): The text to be written to the PDF.
                               Can be a single string or a list of strings.
        output_pdf_path (str): The path to save the output PDF file.
    """
    try:
        pdf = FPDF()
        pdf.add_page()

        # Add a font that supports Persian characters
        # Make sure you have a suitable .ttf font file.
        # For this example, we assume a font like 'Vazir.ttf' is available.
        # We will need to add the font file to the project.
        try:
            pdf.add_font('Vazir', '', 'Vazir.ttf', uni=True)
            pdf.set_font('Vazir', '', 12)
        except RuntimeError:
            print("Warning: Vazir font not found. Using default font. Persian text may not render correctly.")
            pdf.set_font('Arial', '', 12)

        if isinstance(content, list):
            text_to_write = '\n'.join(content)
        else:
            text_to_write = content

        # Reshape and get display text for each line to handle RTL correctly
        for line in text_to_write.split('\n'):
            display_line = _get_display_text(line)
            pdf.multi_cell(0, 10, display_line, 0, 'R') # 'R' for right alignment

        pdf.output(output_pdf_path)
        print(f"Successfully exported content to {output_pdf_path}")

    except Exception as e:
        print(f"An error occurred during PDF export: {e}")


if __name__ == '__main__':
    # This is an example of how to use the function.
    # We will create a dummy docx for testing.
    # In a real scenario, the user would provide the file.
    print("This script is intended to be used as a library.")
    print("Example usage will be in the main application file.")