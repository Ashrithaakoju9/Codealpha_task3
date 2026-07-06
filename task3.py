import re

def extract_emails(input_file, output_file):
    """
    Extract all email addresses from a text file and save them line‑by‑line
    into another file.
    """
    try:
        with open(input_file, 'r', encoding='utf-8') as infile:
            content = infile.read()
    except FileNotFoundError:
        print(f"Error: Input file '{input_file}' not found.")
        return
    except Exception as e:
        print(f"Error reading input file: {e}")
        return

    # Simple regex to match most email addresses
    # This pattern is not perfect but works for common formats.
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(email_pattern, content)

    # Remove duplicates while preserving order
    seen = set()
    unique_emails = []
    for email in emails:
        if email not in seen:
            seen.add(email)
            unique_emails.append(email)

    if not unique_emails:
        print("No email addresses found.")
        return

    try:
        with open(output_file, 'w', encoding='utf-8') as outfile:
            for email in unique_emails:
                outfile.write(email + '\n')
        print(f"Found {len(unique_emails)} unique email(s). Saved to '{output_file}'.")
    except Exception as e:
        print(f"Error writing to output file: {e}")

if __name__ == "__main__":
    # Example usage – change filenames as needed
    input_filename = "sample.txt"   # file to read from
    output_filename = "emails.txt"  # file to write emails to

    print("Email Extractor")
    print(f"Reading from: {input_filename}")
    print(f"Writing to:   {output_filename}")
    extract_emails(input_filename, output_filename)