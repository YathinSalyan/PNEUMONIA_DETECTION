class GradCAM:
    def __init__(self, model, class_indices, last_conv_layer_name):
        self.model = model
        self.class_indices = class_indices
        self.last_conv_layer_name = last_conv_layer_name

    def generate_heatmap(self, img_array):
        grad_model = tf.keras.models.Model(
            [self.model.inputs], 
            [self.model.get_layer(self.last_conv_layer_name).output, self.model.output]
        )

        with tf.GradientTape() as tape:
            conv_outputs, predictions = grad_model(img_array)
            class_idx = tf.argmax(predictions[0])
            loss = predictions[:, class_idx]

        grads = tape.gradient(loss, conv_outputs)
        pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))
        conv_outputs = conv_outputs[0]
        heatmap = conv_outputs @ pooled_grads[..., tf.newaxis]
        heatmap = tf.squeeze(heatmap)

        # Normalize between 0 and 1
        heatmap = tf.maximum(heatmap, 0) / tf.math.reduce_max(heatmap)
        return heatmap.numpy()

    def superimpose_on_image(self, original_img, heatmap, alpha=0.4):
        import cv2
        original_img = np.array(original_img)
        heatmap = cv2.resize(heatmap, (original_img.shape[1], original_img.shape[0]))
        heatmap = np.uint8(255 * heatmap)
        heatmap = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)
        superimposed_img = cv2.addWeighted(original_img, 1 - alpha, heatmap, alpha, 0)
        
        # Show image
        plt.imshow(superimposed_img)
        plt.axis('off')
        plt.title('Grad-CAM')
        plt.show()
