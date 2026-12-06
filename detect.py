from ultralytics import YOLO

# Load the pretrained YOLO model
model = YOLO("yolo11n.pt")

# Detect objects in an image
results = model(r"D:\Vehicle_Detection\idd20k_lite\leftImg8bit\train\1\092468_image.jpg",conf=0.20,imgsz=1280)

# Display the results
results[0].show()
