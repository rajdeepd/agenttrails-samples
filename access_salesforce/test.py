#aTUYHQrcu8AX30ebJ4HiocMA
import os

from dotenv import load_dotenv

load_dotenv()
user_name = os.getenv('USER_NAME')
pwd =os.getenv('PASSWORD')
security_token = os.getenv('SECURITY_TOKEN')
from simple_salesforce import Salesforce
#sf = Salesforce(instance='orgfarm-6763609f59-dev-ed.develop.lightning.force.com', session_id='')
#print(sf)

sf = Salesforce(username=user_name, password=pwd,
                security_token=security_token)
contact = sf.Contact.get('003gL00000BGCJpQAP')
print(contact)