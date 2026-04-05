# AI Image Detector using SVD

This is a proof-of-concept web application that classifies images as "Likely AI-generated" or "Likely Real" using Singular Value Decomposition (SVD), specifically analyzing the effective rank of the image.

## Setup Instructions

1. **Create and activate a virtual environment (optional but recommended)**:
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

2. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Flask application**:
   ```bash
   python app.py
   ```

4. **Access the application**:
   Open a web browser and go to `http://127.0.0.1:5000`

## How it Works
1. The user uploads an image. 
2. The image is converted into an $m \times n$ grayscale matrix.
3. Singular Value Decomposition (SVD) is performed on the normalized matrix to extract singular values ($S$).
4. The Effective Rank is geometrically derived using the formula:
   $$\text{rank}_{eff} = \frac{(\sum S)^2}{\sum(S^2)}$$
5. If the effective rank is greater than the configured threshold (50), the image is classified as "Likely AI-generated". Otherwise, "Likely Real".
