from flask import request as FlaskRequest
from typing import Dict, List
from src.drivers.interfaces.drive_handler_interface import DriveHandlerInterface

from src.errors.http_unprocessable_entity import HttpUnprocessableEntityError
from src.errors.http_bad_request import HttpBadRequestError


class Calculator3:
  def __init__(self, driver_handler: DriveHandlerInterface):
    self.__driver_handler = driver_handler

  def calculate(self, request: FlaskRequest) -> Dict:
    body = request.json
    input_data = self.__validate_body(body)

    variance = self.__calculate_variance(input_data)
    multiplication = self.__calculate_mutiplication(input_data)

    self.varify_result(variance=variance, multiplication=multiplication)
    response = self.__format_response(variance)
    return response

  def __validate_body(self, body: Dict) -> List[float]:
    if "numbers" not in body:
      raise HttpUnprocessableEntityError("body mal formatado!")
    
    return body['numbers']  

  def __calculate_variance(self, numbers: List[float]) -> float:
    variance = self.__driver_handler.variance(numbers=numbers)
    return variance

  def __calculate_mutiplication(self, numbers: List[float]) -> float: 
    multiplication = 1
    for num in numbers: multiplication *= num
    return multiplication

  def varify_result(self, variance: float, multiplication: float) -> None:
    if variance < multiplication:
      raise HttpBadRequestError('Falha no processo: Variância menor que multiplicação')

  def __format_response(self, result) -> Dict:
    return {
      "data": {
        "Calculator": 3,
        "result": round(float(result), 2),
        "Success": True
      }
    }