from flask import request as FlaskRequest
from typing import Dict
from src.errors.http_unprocessable_entity import HttpUnprocessableEntityError

class Calculator1:
  def calculate(self, request: FlaskRequest) -> Dict:
    body = request.json
    input_data = self.__validate_body(body)

    a_part = self.__divided_by_three(input_data)

    first_part = self.__first_part_calc(a_part)
    second_part = self.__second_part_calc(a_part)
    third_part = a_part

    result = self.__sum_parts(first_part, second_part, third_part)
    response = self.__format_response(result)

    return response

  def __validate_body(self, body: Dict) -> float:
    if "number" not in body:
      raise HttpUnprocessableEntityError("body mal formatado!")

    return body['number']

  def __divided_by_three(self, number: float) -> float:
    a_part = number / 3
    return a_part
  
  def __first_part_calc(self, a_part: float) -> float:
    calc = ((a_part / 4 + 7) ** 2) * 0.257
    return calc

  def __second_part_calc(self, a_part: float) -> float:
    calc = ((a_part ** 2.121) / 5) + 1
    return calc

  def __sum_parts(self, first_part: float, second_part: float, third_part: float) -> float:
    result = first_part + second_part + third_part
    return result 

  def __format_response(self, result):
    return {
      "data": {
        "Calculator": 1,
        "result": round(result, 2)
      }
    }