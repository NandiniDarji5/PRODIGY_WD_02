from PIL import Image
import os

def encrypt_decrypt_image(input_path, output_path, key):
    # Open the image
    img = Image.open(input_path)
    pixels = img.load()

    # Get size
    width, height = img.size

    # Encrypt/Decrypt pixels
    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            # XOR each RGB component with the key
            r_new = r ^ key
            g_new = g ^ key
            b_new = b ^ key

            pixels[x, y] = (r_new, g_new, b_new)

    # Save result
    img.save(output_path)
    print(f"Image saved to: {output_path}")


# === USER SETTINGS ===
mode = input("Type 'e' to encrypt or 'd' to decrypt: ").strip().lower()
img_path = input("Enter image file path: ").strip()
key = int(input("Enter encryption key (0–255): ").strip())

# === OUTPUT PATH ===
filename, ext = os.path.splitext(img_path)
output_path = filename + ("_encrypted" if mode == 'e' else "_decrypted") + ext

# === RUN ===
encrypt_decrypt_image(img_path, output_path, key)
