import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from gradcam import GradCAM

# Load your trained CNN model
# Be sure the path is correct
model = load_model('PNEUMONIA_CNN.h5')

# Define the image path you want to explain
image_path = r"D:\PNEUMONIA_DETECTION\Dataset\test\PNEUMONIA\BACTERIA-40699-0002.jpeg"

# Define the last convolutional layer name
# You can get this by printing model.summary()
last_conv_layer_name = "conv2d_1" # This is a placeholder, check your model summary

# Load and preprocess the image
img = image.load_img(image_path, target_size=(128, 128))
img_array = image.img_to_array(img) / 255.0
img_array = np.expand_dims(img_array, axis=0)

# Create a Grad-CAM instance
grad_cam = GradCAM(model, class_indices=val_generator.class_indices, last_conv_layer_name=last_conv_layer_name)

# Generate the heatmap for the predicted class
heatmap = grad_cam.generate_heatmap(img_array)

# Superimpose the heatmap on the original image
grad_cam.superimpose_on_image(img, heatmap)

# NOTE: The `gradcam` library provides these functions to generate and visualize the heatmap.
# The exact implementation may vary slightly depending on the specific library you choose.