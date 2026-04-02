import requests
import json
import time
from datetime import datetime


def load_services():

    with open('services.json','r') as file:
        data=json.load(file)
    return data['services']

def check_service(service):

    try:

        response=requests.get(service['url'],timeout=5)
        if response.status_code==200:
            status="up"
        else:
            status="down"
        response_time=round(response.elapsed.total_seconds()*1000,2)
    except requests.exceptions.RequestException:
        status="down"
        response_time=None

    return {

        "name":service['name'],
        "status":status,
        "response_time":response_time,
        "timestamp":datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

def run_monitor():

   data=load_services()

   while True: 

      for service in data:
        result=check_service(service)
        print(f"[{result['timestamp']}] {result['name']} — {result['status'].upper()} | {result['response_time']}ms")
      time.sleep(10)


if __name__=="__main__":
    run_monitor()



    


