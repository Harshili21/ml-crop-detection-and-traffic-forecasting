from docx import Document

def main():
    doc = Document()
    doc.add_heading('Project 5 — Crop & Weed Detection — Summary', level=1)
    doc.add_paragraph('Date: July 5, 2026')

    doc.add_heading('Dataset Overview', level=2)
    doc.add_paragraph('Total augmented images: 1300')
    doc.add_paragraph('Training images (80%): 1040')
    doc.add_paragraph('Validation images (20%): 260')

    doc.add_heading('Dataset YAML', level=2)
    doc.add_paragraph('''path: ./dataset
train: images/train
val: images/val

nc: 2
names:
  0: crop
  1: weed
''')

    doc.add_heading('Training Script', level=2)
    doc.add_paragraph('File: train_crop.py')
    doc.add_paragraph('Command to run: python train_crop.py')
    doc.add_paragraph('Configuration: pretrained yolov8n.pt, epochs=50, imgsz=512, batch=16, device="cpu" (change to "cuda" if available)')

    doc.add_heading('Results & Outputs', level=2)
    doc.add_paragraph('Training logs and outputs will be saved to:\nruns/detect/crop_weed_yolov8\nBest weights: runs/detect/crop_weed_yolov8/weights/best.pt')

    doc.add_heading('Notes', level=2)
    doc.add_paragraph(' - Dataset labels are in YOLO format and were split alongside images.\n - Training was started on CPU; expect longer runtimes.\n - For faster training, use an NVIDIA GPU and set device="cuda" in train_crop.py.')

    out_name = 'Project5_summary.docx'
    doc.save(out_name)
    print(f"Created {out_name}")

if __name__ == '__main__':
    main()
