def add(a,b):
  return a+b
def sub(a,b):
  return a-b
def mul(a,b):
  return a*b
def div(a,b):
  return a/b
operators_dict={'+':add,
                '-':sub,
                '*':mul,
                '/':div}
for symbol in operators_dict:
    print(symbol)
def calculator():
    number1=int(input('Enter number:'))
    please_continue=True
    while please_continue:
      operator=input('Enter operation')
      number2=int(input('Enter second number:'))
      calculation=operators_dict[operator]
      output=calculation(number1,number2)
      print(f'{number1}{operator}{number2}={output}')
      should_continue=input(f'enter \'y\' to continue calculation with {output} or \'n\' to start new calculation or \'x\' to exit:').lower()
      if should_continue=='y':
        number1=output
      if should_continue=='n':
        calculator()
      if should_continue=='x':
        please_continue=False
        print('Thank You')
calculator()
