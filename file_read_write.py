# file_read_write.py

def file_read_write(input_file, output_file):
    try:
        with open(input_file, "r") as f:
            content = f.read()

        # Modify content (example: convert to uppercase)
        modified_content = content.upper()

        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"✅ Successfully written modified content to '{output_file}'")

    except FileNotFoundError:
        print(f"❌ Error: File '{input_file}' not found.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Example usage
if __name__ == "__main__":
    file_read_write("input.txt", "output.txt")
