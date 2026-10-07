""" hello.py
    A typical hello world python script.
    We show the two ways to run python scripts.
"""

# 1. simple and easy, print statement
print("Hello world!")

# 2a. make it a function
def hello_world():
    print("hello world")

# 2b. call the function to get it to print
hello_world()

# define a list
ex = ["hello", np.zeros(8), ["another", "list"]]
print(ex)  # prints "hello"

# define a dictionary with xarray DataArrays
# scream_dataarray = xr.open_dataset()
ex_dict = {"SCREAM":scream_dataarray, "ERA5":{"2002-10-29":era_datarray}}
# get the data from the dictionary
ex_dict["SCREAM"] # returns scream_dataarray

# another method to organize things could be classes! (Very proper way)