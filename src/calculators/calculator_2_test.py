from .calculator_2 import Calculator2
from pytest import raises
from typing import Dict, List
from src.drivers.interfaces.drive_handler_interface import DriveHandlerInterface

class MockRequest:
  def __init__(self, body: Dict) -> None:
    self.json = body

class MockDriverHandler(DriveHandlerInterface):
  def standard_derivation(self, numbers: List[float]) -> float:
    return 3
  def variance(self, numbers):
    return 3

def test_calculate():
  mock_request = MockRequest(body={"numbers": [2.12, 12.1, 3.13]})

  drive_handler = MockDriverHandler()
  calc = Calculator2(drive_handler=drive_handler)

  response = calc.calculate(mock_request)

  assert isinstance(response, dict)
  assert "data" in response
  assert "Calculator" in response["data"]
  assert "result" in response["data"]
  assert response["data"]["Calculator"] == 2
  assert response["data"]["result"] == 3.0


  
def test_calculate_with_body_error():
  mock_request = MockRequest(body={ "something": [2.12, 12.1, 3.13] })

  drive_handler = MockDriverHandler()
  calc = Calculator2(drive_handler=drive_handler)
  
  with raises(Exception) as excinfo:
    calc.calculate(mock_request)

  assert str(excinfo.value) == "body mal formatado!"
