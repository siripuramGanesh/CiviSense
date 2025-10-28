from pathlib import Path
import pandas as pd
from evidently.report import Report
from evidently.metric_preset import DataDriftPreset
import numpy as np

# Synthetic 'features' for report: edge density and laplacian variance from images
# (In production, you'd collect these online from the CV service)

data_dir = Path("data/monitoring"); data_dir.mkdir(parents=True, exist_ok=True)
ref = pd.DataFrame({"edge_density": np.random.beta(2,8,1000), "lap_var": np.random.gamma(2,2,1000)})
cur = pd.DataFrame({"edge_density": np.random.beta(3,7,1000), "lap_var": np.random.gamma(2.2,2,1000)})
rep = Report(metrics=[DataDriftPreset()])
rep.run(reference_data=ref, current_data=cur)
rep.save_html(str(data_dir/"drift_report.html"))
print("Saved drift report →", data_dir/"drift_report.html")
