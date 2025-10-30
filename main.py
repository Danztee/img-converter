from PIL import Image
import os

# Folder containing your JPG images
input_folder = "portrait_input"
output_folder = "portrait_output"

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Loop through all files in the input folder
for filename in os.listdir(input_folder):
    if filename.lower().endswith((".jpg", ".jpeg")):
        jpg_path = os.path.join(input_folder, filename)
        png_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".png")
        
        # Open and convert image
        with Image.open(jpg_path) as img:
            img.save(png_path, "PNG")
            print(f"✅ Converted: {filename} → {os.path.basename(png_path)}")

print("🎉 All JPG images have been converted to PNG!")
 