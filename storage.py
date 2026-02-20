import json
import os
from models import Bill

DATA_FILE = 'data/bills.json'

def load_bills():
    if not os.path.exists(DATA_FILE):
        return []
    
    with open(DATA_FILE,'r',encoding = 'utf-8') as f:
        data = json.load(f)
    
    return [Bill.from_dict(item) for item in data]

def save_bills(bills):
    with open(DATA_FILE,'w',encoding = 'utf-8') as f:
        json.dump([bill.to_dict() for bill in bills],f,ensure_ascii = False,indent = 2)

def add_bills(bill):
    bills = load_bills()
    bills.append(bill)
    save_bills(bills)