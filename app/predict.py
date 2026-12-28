import tensorflow as tf 
from tensorflow import keras

import cv2 as cv
import numpy as np 

model = keras.models.load_model("model.keras")

def predict(path):
    img = cv.imread(path)
    img = cv.resize(img ,(28,28))

    gray_image = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    gray_image = gray_image.reshape(28,28,1)

    prediction = model.predict(np.expand_dims(gray_image , axis=0),verbose = 0)

    
    num = prediction.argmax()
    #confident = prediction[0][prediction.argmax()]
    
    return num 
