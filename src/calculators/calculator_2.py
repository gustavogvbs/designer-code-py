from flask import request as FlaskRequest
from typing import Dict, List
from src.drivers.interfaces.drive_handler_interface import DriveHandlerInterface

from src.errors.http_unprocessable_entity import HttpUnprocessableEntityError


class Calculator2:
  def __init__(self, drive_handler: DriveHandlerInterface):
    self.__driver_handle = drive_handler

  def calculate(self, request: FlaskRequest) -> Dict:
    body = request.json
    input_data = self.__validate_body(body)
    result = self.__process_data(input_data)

    response = self.__format_response(result)
    return response
  
  def __validate_body(self, body: Dict) -> List[float]:
    if "numbers" not in body:
      raise HttpUnprocessableEntityError("body mal formatado!")
    
    return body['numbers']

  def __process_data(self, input_data: List[float]) -> float:
    first_process_result = [(num * 11) ** 0.95 for num in input_data]
    result = self.__driver_handle.standard_derivation(first_process_result)
    return 1/result

  def __format_response(self, result):
    return {
      "data": {
        "Calculator": 2,
        "result": round(float(1 / result), 2)
      }
    }