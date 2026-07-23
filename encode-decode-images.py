from PIL import Image

def encode_message(image_path, message, output_path):
    #Open image
    img = Image.open(image_path)

    #Convert image to RGB
    img = img.convert('RGB')
    encoded = img.copy()
    width, height = img.size

    message += "###END###"  # Delimiter to indicate end of message

    binary_message = ''.join(format(ord(char), '08b') for char in message)


    #Loop over every pixel in the image
    data_index = 0
    for y in range(height):
        for x in range(width):
            if data_index < len(binary_message):
                r, g, b = img.getpixel((x, y))
                #Modify the least significant bit (red)
                r = (r & ~1) | int(binary_message[data_index])
                encoded.putpixel((x,y), (r, g, b))
                data_index += 1
            else:
                break

    #Save the encoded image
    encoded.save(output_path)
    print("Message hidden in ", output_path)

def decode_message(image_path):
    #Open image
    img = Image.open(image_path)

    #Convert image to RGB
    img = img.convert('RGB')
    width, height = img.size

    binary_message = ""
    for y in range(height):
        for x in range(width):
            r, g, b = img.getpixel((x, y))
            binary_message += str(r & 1)  # Extract the least significant bit (red)

    #Convert binary message to string
    message = ""
    for i in range(0, len(binary_message), 8):
        byte = binary_message[i:i+8]
        if len(byte) < 8:
            break
        char = chr(int(byte, 2))
        message += char
        if message.endswith("###END###"):
            break

    return message.replace("###END###", "")



print("Steganography Program")
print("1. Encode a message")
print("2. Decode a message")
choice = input("Enter your choice (1 or 2): ")

if choice == '1':
    image_path = input("Enter the path of the image to encode: ")
    message = input("Enter the message to hide: ")
    output_path = input("Enter the output path for the encoded image: ")
    encode_message(image_path, message, output_path)
elif choice == '2':
    image_path = input("Enter the path of the image to decode: ")
    decoded_message = decode_message(image_path)
    print("Decoded message:", decoded_message)