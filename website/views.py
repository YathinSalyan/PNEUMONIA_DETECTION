from flask import Flask, Blueprint, render_template, request, jsonify,session,flash
from predict_utils import predict_image
from werkzeug.utils import secure_filename
from flask_login import login_required, current_user
import os
from tensorflow.keras.models import load_model
import numpy as np
from flask import send_file
from flask import send_file, current_app
import os

views = Blueprint('views',__name__)

model = load_model(('PNEUMONIA_CNN.h5'))
class_indices = {'NORMAL': 0, 'PNEUMONIA': 1}


@views.route('/')
@login_required
def home():
    if '_user_id' not in session:
        flash('Please Login','error')
        return render_template('login.html')
        
    return render_template('home.html')

@views.route('/about')
@login_required
def about():
    return render_template('about.html')

@views.route('/contact')
@login_required
def contact():
    return render_template('contact.html')

@views.route('/methodology')
@login_required
def methodology():
    return render_template('methodology.html')

@views.route('/predict', methods=['GET', 'POST'])
@login_required
def predict():
    # Handle POST requests for image prediction
    if request.method == 'POST':
        # Check if 'image' file is in the request
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided in the request'}), 400 # Changed 404 to 400 for bad request

        file = request.files['image']

        # Check if a file was actually selected
        if file.filename == '':
            return jsonify({'error': 'No selected image file'}), 400 # Changed 404 to 400

        # Validate file type if necessary (e.g., based on filename extension)
        # You might want to add more robust file type validation here
        allowed_extensions = {'png', 'jpg', 'jpeg', 'dcm'}
        if '.' not in file.filename or \
           file.filename.rsplit('.', 1)[1].lower() not in allowed_extensions:
            return jsonify({'error': 'Invalid file type. Supported: PNG, JPG, JPEG, DICOM.'}), 400

        try:
            filename = secure_filename(file.filename)
            upload_folder = 'website/static/uploads' # It's good practice to put uploaded files in a subfolder
            os.makedirs(upload_folder, exist_ok=True) # Ensure the directory exists
            filepath = os.path.join(upload_folder, filename)
            file.save(filepath)

            # Call your prediction function
            # Ensure model and class_indices are available globally or passed correctly
            if model is None or class_indices is None:
                return jsonify({'error': 'AI model not loaded on server.'}), 500

            predicted_class, confidence = predict_image(model, filepath, class_indices)
            print(predicted_class,"  ", confidence)
            confidence=float(confidence)

            # Construct the URL for the saved image
            # Use url_for or f-string with a correct path structure
            image_url = f'/static/uploads/{filename}' # Corrected image_path construction

            return jsonify({
                'prediction': predicted_class,
                'confidence': confidence,
                'image_path': image_url # Send the URL back to the client
            }), 200 # Explicitly set status to 200 for success

        except Exception as e:
            # General error handling for unexpected issues during file saving or prediction
            print(f"Server error during prediction: {e}") # Log the error for debugging
            return jsonify({'error': f'An internal server error occurred: {str(e)}'}), 500

    # Handle GET requests: Render the upload form page
    return render_template('predict.html')

from flask import send_file, current_app
import os

@views.route('/download-report')
def download_report():
    report_path = os.path.join(current_app.root_path, 'static', 'reports', 'pneumonia_report.pdf')

    # Debug tip: Print the full path (optional)
    print("Looking for report at:", report_path)

    return send_file(report_path, as_attachment=True)
