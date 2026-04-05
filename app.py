import os
import cv2
import numpy as np
from flask import Flask, render_template, request

app = Flask(__name__)
# Configurations
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024 # 16 MB limit

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def calculate_sharpness_score(image_path):
    # Read the image in grayscale
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise Exception("Could not read the image")

    # Apply Laplacian filter
    # Use CV_64F to prevent overflow or absolute value wrap-around
    laplacian = cv2.Laplacian(img, cv2.CV_64F)
    
    # Compute variance of the result
    sharpness_score = laplacian.var()

    return sharpness_score

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    sharpness_score = None
    threshold = 50.0
    error = None

    if request.method == 'POST':
        if 'image' not in request.files:
            error = 'No image provided.'
        else:
            file = request.files['image']
            if file.filename == '':
                error = 'No selected file.'
            elif file:
                filename = 'uploaded_image' + os.path.splitext(file.filename)[1]
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                
                try:
                    # Score is variance from Laplacian
                    sharpness_score = calculate_sharpness_score(filepath)
                    
                    if sharpness_score > threshold:
                        result = "Sharp / Likely AI"
                    else:
                        result = "Blurry / Likely Real"
                except Exception as e:
                    error = f"Error processing image: {str(e)}"
                finally:
                    # Clean up the file after processing
                    if os.path.exists(filepath):
                        os.remove(filepath)

    return render_template('index.html', result=result, score=sharpness_score, threshold=threshold, error=error)

if __name__ == '__main__':
    app.run(debug=True)
