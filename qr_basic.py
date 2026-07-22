import qrcode

def generate_qr():
    # User se data lena
    data = input("Enter the text or URL for QR code: ")

    # Empty input check
    if data.strip() == "":
        print("Error: You didn't enter anything. Skipping this one.")
        return

    # User se filename lena
    filename = input("Enter a name for this QR code (without .png): ")

    if filename.strip() == "":
        filename = "qr_output"  # default name agar user kuch na de

    # QR code object create karna
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    # filename ke aage .png add karna
    full_filename = filename.strip() + ".png"
    img.save(full_filename)

    print(f"QR code generated successfully! Saved as {full_filename}")


# Main loop - jab tak user "no" na bole, chalta rahega
while True:
    generate_qr()

    again = input("Do you want to generate another QR code? (yes/no): ")

    if again.strip().lower() != "yes":
        print("Alright, exiting the program. Thanks for using QR Generator!")
        break
