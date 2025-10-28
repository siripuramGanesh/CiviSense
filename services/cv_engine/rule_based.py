import cv2, numpy as np
from dataclasses import dataclass

@dataclass
class CVResult:
    crack_score: float
    spall_score: float
    edges_per_px: float

def analyze_image(bgr):
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    # enhance contrast slightly
    gray = cv2.equalizeHist(gray)
    # Canny edges
    edges = cv2.Canny(gray, 50, 150)
    edges_per_px = float(edges.mean())/255.0
    # morphological skeleton-like thin edges
    kernel = np.ones((3,3), np.uint8)
    thin = cv2.morphologyEx(edges, cv2.MORPH_OPEN, kernel)
    # crack score: combine edge density + thinness
    crack_score = float(0.6*edges_per_px + 0.4*thin.mean()/255.0)
    # spall proxy: high-variance blobs (Laplacian variance)
    lap = cv2.Laplacian(gray, cv2.CV_64F)
    spall_score = float(np.clip(lap.var()/2000.0, 0, 1))
    return CVResult(crack_score=crack_score, spall_score=spall_score, edges_per_px=edges_per_px)
