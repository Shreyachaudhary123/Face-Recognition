import cv2
import numpy as np

# Load the face dataset
data = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

# Load the eigenface model
model = cv2.face.EigenFaceRecognizer_create()
model.load('model.xml')

# Start the webcam
cap = cv2.VideoCapture(0)

while True:
    # Capture a frame from the webcam
    ret, frame = cap.read()

    # Convert the frame to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces in the frame
    faces = data.detectMultiScale(gray, 1.3, 5)

    # Loop through the detected faces
    for (x, y, w, h) in faces:
        # Crop the face from the frame
        face = gray[y:y+h, x:x+w]

        # Resize the face to the same size as the training data
        face = cv2.resize(face, (200, 200))

        # Predict the identity of the face
        label, confidence = model.predict(face)

        # Draw a rectangle around the face
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

        # Add the label to the frame
        cv2.putText(frame, label, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

    # Show the frame
    cv2.imshow('Frame', frame)

    # Break the loop if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the webcam
cap.release()

# Close all windows
cv2.destroyAllWindows()










# Create a menu bar
menu_bar = tk.Menu(window)

# Create a menu with commands for running the programs
program_menu = tk.Menu(menu_bar, tearoff=0)
program_menu.add_command(
    label="Face Detection for sample image", command=run_program_1)
program_menu.add_command(
    label="Face Detection for Live Webcam", command=run_program_2)
menu_bar.add_cascade(label="OpenCV Recognition", menu=program_menu)

# Display the menu bar
window.config(menu=menu_bar)