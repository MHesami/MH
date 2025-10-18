import argparse
import os
from library_manager import add_document, search_documents, export_to_pdf

# A placeholder for the font file.
# In a real application, you'd ensure this font is distributed with the app.
FONT_FILE = "Vazir.ttf"

def main():
    parser = argparse.ArgumentParser(description="A personal document library manager.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # 'add' command
    add_parser = subparsers.add_parser("add", help="Add a .docx document to the library.")
    add_parser.add_argument("filepath", type=str, help="The path to the .docx file.")

    # 'search' command
    search_parser = subparsers.add_parser("search", help="Search for text in the library.")
    search_parser.add_argument("query", type=str, help="The text to search for.")

    # 'export' command
    export_parser = subparsers.add_parser("export", help="Export search results to a PDF.")
    export_parser.add_argument("query", type=str, help="The search query to find content to export.")
    export_parser.add_argument("output_path", type=str, help="The path for the output PDF file.")

    args = parser.parse_args()

    if args.command == "add":
        add_document(args.filepath)

    elif args.command == "search":
        results = search_documents(args.query)
        if not results:
            print("No results found.")
        else:
            print(f"Found {len(results)} matching document(s):")
            for filename, paragraphs in results.items():
                print(f"\n--- In document: {filename} ---")
                for para in paragraphs:
                    print(f"  - {para}")

    elif args.command == "export":
        # First, check if the font exists, as it's crucial for PDF export.
        if not os.path.exists(FONT_FILE):
             print(f"Error: Font file '{FONT_FILE}' not found.")
             print("Please place the font file in the same directory as the script.")
             return

        print(f"Searching for '{args.query}' to export...")
        results = search_documents(args.query)
        if not results:
            print("No content found for the given query. Cannot create PDF.")
            return

        # Combine all found paragraphs into a single list
        all_paragraphs = []
        for filename, paragraphs in results.items():
            all_paragraphs.append(f"--- بخش یافت شده در: {filename} ---")
            all_paragraphs.extend(paragraphs)
            all_paragraphs.append("\n") # Add some space between sections

        print(f"Found content. Exporting to {args.output_path}...")
        export_to_pdf(all_paragraphs, args.output_path)

if __name__ == "__main__":
    # To run this from the command line, you would use commands like:
    # python main.py add "path/to/your/document.docx"
    # python main.py search "some text"
    # python main.py export "some text" "output.pdf"
    main()