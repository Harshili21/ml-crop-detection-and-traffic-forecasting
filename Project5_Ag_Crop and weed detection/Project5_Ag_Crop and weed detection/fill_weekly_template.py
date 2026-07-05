from docx import Document

# Load the template if available in the current folder; otherwise create from scratch
template_name = 'Weekly Report format UPDATED.docx'
output_name = 'Weekly_Report_filled.docx'

summary_text = {
    'title': 'Weekly Report — Project 5: Crop & Weed Detection',
    'date': 'July 5, 2026',
    'dataset_overview': [
        'Total augmented images: 1300',
        'Training images (80%): 1040',
        'Validation images (20%): 260'
    ],
    'dataset_yaml': "path: ./dataset\ntrain: images/train\nval: images/val\n\nnc: 2\nnames:\n  0: crop\n  1: weed\n",
    'training': [
        'Script: train_crop.py',
        'Command: python train_crop.py',
        'Config: pretrained yolov8n.pt, epochs=50, imgsz=512, batch=16, device="cpu"'
    ],
    'outputs': [
        'Runs dir: runs/detect/crop_weed_yolov8',
        'Best weights: runs/detect/crop_weed_yolov8/weights/best.pt'
    ],
    'notes': [
        'Labels are in YOLO format and were split with images.',
        'Training started on CPU; use GPU (device="cuda") for much faster training.'
    ]
}

try:
    doc = Document(template_name)
except Exception:
    doc = Document()

# Clear existing paragraphs if template was blank or we want to append
# Append summary sections
doc.add_heading(summary_text['title'], level=1)
doc.add_paragraph(f"Date: {summary_text['date']}")

doc.add_heading('Dataset Overview', level=2)
for line in summary_text['dataset_overview']:
    doc.add_paragraph(line)

doc.add_heading('Dataset YAML', level=2)
doc.add_paragraph(summary_text['dataset_yaml'])

doc.add_heading('Training', level=2)
for line in summary_text['training']:
    doc.add_paragraph(line)

doc.add_heading('Results & Outputs', level=2)
for line in summary_text['outputs']:
    doc.add_paragraph(line)

doc.add_heading('Notes', level=2)
for line in summary_text['notes']:
    doc.add_paragraph(line)

# Save filled document
doc.save(output_name)
print(f"Saved {output_name}")
