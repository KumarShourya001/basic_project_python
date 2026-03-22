from requests import get
from pprint import PrettyPrinter



printer = PrettyPrinter()
def get_currencies():
    Api_Key="885497b4a81c50eb3e7a6e1f"
    endpoint=f"https://v6.exchangerate-api.com/v6/{Api_Key}/latest/USD"
    data=get(endpoint).json()['conversion_rates']
    data=list(data.items())
    data.sort()
    return data
def print_currencies(currencies):
    for name, currency in currencies:
        print(f"{name}-{currency}")

def exchange_rate(currency1,currency2):
    Api_Key="885497b4a81c50eb3e7a6e1f"
    endpoint=f"https://v6.exchangerate-api.com/v6/{Api_Key}/pair/{currency1}/{currency2}"
    response=get(endpoint)
    data=response.json()
    if len(data)==0:
        print('Invalid Currencies')
        return
    rate=list(data.values())[-1]
    print(f"Excahnge Rate for {currency1}-->{currency2} ={rate}")
    return rate

def convert(currency1,currency2,amount):
    rate=exchange_rate(currency1,currency2)
    if rate is None:
        return 
    try:
        amount=float(amount)
    except:
        print("invalid amount.")
        return
    converted_amount=rate*amount
    print(f"{amount} {currency1} is equal to  {converted_amount} in {currency2}")
    return converted_amount


data=get_currencies()
amount=float(input("Enter the amount : "))
convert("USD","INR",amount)

