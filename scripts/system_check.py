import sys
import torch
import cv2
import numpy as np
import ultralytics

print("=" * 50)
print("THESIS PROJECT - SYSTEM CHECK")
print("=" * 50)

print("Python:", sys.version.split()[0])
print("PyTorch:", torch.__version__)
print("OpenCV:", cv2.__version__)
print("NumPy:", np.__version__)
print("Ultralytics:", ultralytics.__version__)

print("-" * 50)
print("CUDA available:", torch.cuda.is_available())

if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))
    print("CUDA runtime:", torch.version.cuda)

    test_tensor = torch.rand(1000, 1000, device="cuda")
    result = test_tensor @ test_tensor

    torch.cuda.synchronize()
    print("GPU test: SUCCESS")
    print("Tensor device:", result.device)
else:
    print("GPU test: FAILED")

print("=" * 50)
