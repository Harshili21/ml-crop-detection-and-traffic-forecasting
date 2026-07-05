from ultralytics import YOLO
import os

def main():
    # 1. Double check that the configuration file exists
    yaml_path = "dataset.yaml"
    if not os.path.exists(yaml_path):
        print(f"❌ Error: {yaml_path} not found! Please create it first.")
        return

    # 2. Load a pre-trained nano YOLOv8 model (lightweight, fast to train)
    print("🔄 Initializing pre-trained YOLOv8 nano model...")
    model = YOLO("yolov8n.pt") 

    # 3. Start the fine-tuning training process
    print("🚀 Starting custom training on the Crop & Weed dataset...")
    results = model.train(
        data=yaml_path,      # Path to your dataset configuration file
        epochs=50,           # Number of training loops (adjust based on hardware)
        imgsz=512,           # Target image dimensions from your processing step
        batch=16,            # Number of images per training batch
        device="cpu",        # Change to "cuda" if you have a dedicated NVIDIA GPU
        name="crop_weed_yolov8"
    )
    
    print("✅ Training complete! Performance metrics saved in 'runs/detect/crop_weed_yolov8'")

if __name__ == "__main__":
    main()
