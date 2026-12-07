from .calculator_3 import Calculator3
from pytest import raises
from typing import Dict, List
from src.drivers.numpy_handler import NumpyHandler
class MockRequest:
  def __init__(self, body: Dict) -> None:
    self.json = body

class MockDriverHandlerError:
  def variance(self, numbers: List[float]) -> float:
    return 3.0

class MockDriverHandler:
  def variance(self, numbers: List[float]) -> float:
    return 1000000


def test_calculate_with_variance_error():
  mock_request = MockRequest(body={"numbers": [1, 2, 3, 4, 5]})
  calc = Calculator3(MockDriverHandlerError())

  with raises(Exception) as excinfo:
    calc.calculate(mock_request)

  assert str(excinfo.value) == 'Falha no processo: Variância menor que multiplicação'
  

def test_calculate():
  mock_request = MockRequest(body={"numbers": [1, 1, 1, 1, 100]})
  calc = Calculator3(MockDriverHandler())

  response = calc.calculate(mock_request)
  assert response == {'data': {'Calculator': 3, 'result': 1000000.0, 'Success': True}}
