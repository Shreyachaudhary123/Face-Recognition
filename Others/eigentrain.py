import cv2
import os

# Load the face dataset
data = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

# Load the training data
images = []
labels = []

for i in range(10):
    # Load the face images
    for file in os.listdir(f'data/{i}'):
        image = cv2.imread(f'data/{i}/{file}', 0)
        images.append(image)
        labels.append(i)

# Train the eigenface model
model = cv2.face.EigenFaceRecognizer_create()
model.train(images, np.array(labels))

# Save the model
model.save('model.xml')
