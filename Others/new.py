import cv2
import webbrowser

# Load an image using cv2.imread
image = cv2.imread('test.jpg')

# Save the image as a JPEG file
cv2.imwrite('image.jpeg', image)

# Create the HTML file
html = '''
<html>
  <head>
    <title>Image</title>
  </head>
  <body>
    <h1>Image</h1>
    <img src="image.jpeg">
  </body>
</html>
'''

# Write the HTML to a file
with open('image.html', 'w') as f:
    f.write(html)

# Open the HTML file in a web browser
webbrowser.open('image.html')
