import cgi
import cv2
import numpy as np
from keras.models import load_model

# Parse the form data
form = cgi.FieldStorage()
image = form['image'].value

# Decode and resize the image
image = cv2.imdecode(np.frombuffer(image, np.uint8), cv2.IMREAD_UNCHANGED)
image = cv2.resize(image, (224, 224))

# Load the CNN model
model = load_model('model.h5')

# Use the model to predict the class of the image
prediction = model.predict(image)

# Print the prediction results
print(prediction)
