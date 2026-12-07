from src.calculators.calculator_3 import Calculator3
from src.drivers.numpy_handler import NumpyHandler

def calculator_3_factory():
  calc = Calculator3(driver_handler=NumpyHandler())
  return calc
