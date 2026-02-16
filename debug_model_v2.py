import os
# Must set this before importing tensorflow
os.environ["TF_USE_LEGACY_KERAS"] = "1"
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"

import tensorflow as tf
print(f"TensorFlow version: {tf.__version__}")
# Confirm Keras version
try:
    print(f"Keras version: {tf.keras.__version__}")
except:
    pass

try:
    from tensorflow.keras.models import load_model
    # Try loading with compile=False
    model = load_model("app/dr_model.h5", compile=False)
    print("Model loaded successfully with tf_keras legacy support!")
except Exception as e:
    print(f"Error loading model: {e}")
    import traceback
    traceback.print_exc()
