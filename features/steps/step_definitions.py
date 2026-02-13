from behave import given, when, then
from src.number_rounding import round_number

@given('the value of number "{number}"')
def step_given_number(context, number):
    context.number = float(number)

@when('number of decimal places "{decimal}"')   
def step_when_number_of_decimal_places(context, decimal):
    context.decimal = int(decimal)

@then('I\'m rounding the number "{answer}"')
def step_then_round_number(context, answer):
    expected_answer = float(answer)
    actual_answer = round_number(context.number, context.decimal)
    assert actual_answer == expected_answer, f'Expected {expected_answer}, but got {actual_answer}'
    