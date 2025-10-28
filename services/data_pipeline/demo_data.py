from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path("data/images"); root.mkdir(parents=True, exist_ok=True)
# create synthetic 'cracks' (lines) on concrete-like background
for i in range(3):
    img = Image.new("L", (640, 480), 210)
    d = ImageDraw.Draw(img)
    d.line((20, 100+i*40, 620, 120+i*50), fill=60, width=3)
    d.line((320, 0, 320, 479), fill=90, width=2)
    img.convert("RGB").save(root / f"concrete_{i}.jpg")
print(f"Wrote sample images to {root}")

docs = Path("data/docs"); docs.mkdir(parents=True, exist_ok=True)
(docs/"specs.md").write_text("""# Bridge Inspection SOP
1. Capture high-res deck images every 5 meters.
2. Cracks wider than 3mm require urgent patching.
3. Log GPS and timestamp for each image.""", encoding="utf-8")
(docs/"rfp.md").write_text("""# Pavement Condition Survey RFP
Deliverables include crack density report, severity classification, and GIS-ready shapefiles.""", encoding="utf-8")
print(f"Wrote sample docs to {docs}")
