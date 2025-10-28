import numpy as np, cv2
from services.cv_engine.rule_based import analyze_image

def test_analyze_image_runs():
    # simple synthetic image
    img = np.full((100,100,3), 200, np.uint8)
    cv2.line(img, (10,10), (90,90), (0,0,0), 2)
    res = analyze_image(img)
    assert 0 <= res.crack_score <= 1
    assert 0 <= res.spall_score <= 1
