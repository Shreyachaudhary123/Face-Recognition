# Import necessary libraries
import cv2
import numpy as np
from tkinter import *
from PIL import Image, ImageTk

# Load the trained CNN model
model = cv2.CascadeClassifier('face_detection_model.xml')

# Create the GUI window
window = Tk()
window.title("Face Detection")

# Create a label to display the selected image
label = Label(window)
label.pack()

# Create a function to select an image and run the face detection model on it
def select_image():
    # Open a file dialog and get the selected file's path
    file_path = filedialog.askopenfilename()
    
    # Load the image and convert it to grayscale
    image = cv2.imread(file_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Run the face detection model on the image
    faces = model.detectMultiScale(gray, 1.3, 5)
    
    # Draw a rectangle around the detected faces
    for (x,y,w,h) in faces:
        cv2.rectangle(image,(x,y),(x+w,y+h),(255,0,0),2)
    
    # Convert the image to a PhotoImage object and display it in the label
    image = Image.fromarray(image)
    image = ImageTk.PhotoImage(image)
    label.config(image=image)
    label.image = image

# Create a button to trigger the image selection and face detection
button = Button(window, text="Select Image", command=select_image)
button.pack()

# Run the GUI
window.mainloop()
