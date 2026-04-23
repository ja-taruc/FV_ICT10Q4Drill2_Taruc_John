from pyscript import display, document
import numpy as np
import matplotlib.pyplot as plt

def sample_numpy(e):
   document.getElementById('output').innerHTML = " "


   bottles = np.array(['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun'])
   sold_bottles = np.array([7, 5, 9, 10, 11, 24, 21])
   sample_graph = plt.plot(bottles, sold_bottles)
   plt.show(sample_graph)

 
   plt.title("Bottles Sold")  # adding the graph title
   plt.xlabel("Days")  # adding the x label
   plt.ylabel("Number of Bottles")  # adding the y label