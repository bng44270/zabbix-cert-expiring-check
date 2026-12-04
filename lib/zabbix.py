import requests
from json import load, dumps

class ZabbixConfig:
  def __init__(self,url="http://127.0.0.1",user="Admin",passwd="zabbix"):
    self.API_ENDPOINT = url + "/api_jsonrpc.php"
    self.get_auth_token(user,passwd)
  
  def get_auth_token(self,username,passwd):
    req = {}
    req["jsonrpc"] = "2.0"
    req["method"] = "user.login"
    req["params"] = {}
    req["params"]["username"] = username
    req["params"]["password"] = passwd
    req["id"] = 1

    headers = {}
    headers["Content-Type"] =  "application/json-rpc"

    resp = requests.post(self.API_ENDPOINT, json=req, headers=headers)

    respdata = resp.json()

    if "error" in [a for a in respdata.keys()]:
      if "message" in [a for a in respdata["error"].keys()]:
        print(respdata["error"]["message"])
      if "data" in [a for a in respdata["error"].keys()]:
        print(respdata["error"]["data"])
    else:
      self.TOKEN = respdata["result"]
  
  def import_config_from_file(self,fformat,import_file,rules={}):
    data = ""
    
    with open(import_file,"r") as f:
      data = ''.join(f.readlines())
    
    return self.import_config(fformat,data.strip(),f"File: {import_file}",rules)
      
  def import_config(self,fformat,import_data,details="",rules={}):
    req = {}
    req["jsonrpc"] = "2.0"
    req["method"] = "configuration.import"
    req["params"] = {}
    req["params"]["format"] = fformat
    req["params"]["source"] = import_data
    req["params"]["rules"] = rules
    req["id"] = 1
    
    headers = {}
    headers["Authorization"] = f"Bearer {self.TOKEN}"
    headers["Content-Type"] =  "application/json-rpc"
    
    resp = requests.post(self.API_ENDPOINT, json=req, headers=headers)
    
    respdata = resp.json()
    
    if 'result' in respdata.keys():
      if respdata['result']:
        print(f"Successfully imported {fformat} data ({details})")
    elif 'error' in respdata.keys():
      if 'data' in respdata['error'].keys():
        print(respdata['error']['data'])
      print(dumps(respdata))
  
  def exists_host(self,name):
    req = {}
    req["jsonrpc"] = "2.0"
    req["method"] = "host.get"
    req["params"] = {}
    req["params"]["output"] = "extend"
    req["params"]["filter"] = {}
    req["params"]["filter"]["host"] = [name]
    req["id"] = 1
    
    headers = {}
    headers["Authorization"] = f"Bearer {self.TOKEN}"
    headers["Content-Type"] =  "application/json-rpc"
    
    resp = requests.post(self.API_ENDPOINT, json=req, headers=headers)
    
    respdata = resp.json()
    
    existing_host_id = ""
    
    if "error" in [a for a in respdata.keys()]:
      if "message" in [a for a in respdata["error"].keys()]:
        print(respdata["error"]["message"])
      if "data" in [a for a in respdata["error"].keys()]:
        print(respdata["error"]["data"])
    else:
      if len(respdata["result"]) > 0:
        existing_host_id = respdata["result"][0]["hostid"]
        print(f"Found host {name} with id {existing_host_id}")
    
    return existing_host_id
  
  def create_noif_host(self,name,groupid="",templateid=""):
    req = {}
    req["jsonrpc"] = "2.0"
    req["method"] = "host.create"
    req["params"] = {}
    req["params"]["host"] = name
    
    if groupid:
      req["params"]["groups"] = []
      req["params"]["groups"].append({"groupid":groupid})
    
    if templateid:
      req["params"]["templates"] = []
      req["params"]["templates"].append({"templateid":templateid})
    
    req["id"] = 1
    
    headers = {}
    headers["Authorization"] = f"Bearer {self.TOKEN}"
    headers["Content-Type"] =  "application/json-rpc"
    
    resp = requests.post(self.API_ENDPOINT, json=req, headers=headers)
    
    respdata = resp.json()
    
    new_host_id = ""
    
    if "error" in [a for a in respdata.keys()]:
      print(dumps(respdata))
    else:
      new_host_id = respdata["result"]["hostids"][0]
      print(f"Created host {name} with id {new_host_id}")
    
    return new_host_id
  
  def create_functional_group(self,type,name):
    req = {}
    req["jsonrpc"] = "2.0"
    req["method"] = f"{type}.create"
    req["params"] = {}
    req["params"]["name"] = name
    req["id"] = 1
    
    headers = {}
    headers["Authorization"] = f"Bearer {self.TOKEN}"
    headers["Content-Type"] =  "application/json-rpc"
    
    resp = requests.post(self.API_ENDPOINT, json=req, headers=headers)
    
    respdata = resp.json()
    
    template_group_id = ""
    
    if "error" in [a for a in respdata.keys()]:
      if "message" in [a for a in respdata["error"].keys()]:
        print(respdata["error"]["message"])
      if "data" in [a for a in respdata["error"].keys()]:
        print(respdata["error"]["data"])
    else:
      template_group_id = respdata["result"]["groupids"][0]
      print(f"Created {type} {name} with id {template_group_id}")
    
    return template_group_id
  
  def exists_item(self,itype,ifield,name):
    req = {}
    req["jsonrpc"] = "2.0"
    req["method"] = f"{itype}.get"
    req["params"] = {}
    req["params"]["output"] = "extend"
    req["params"]["filter"] = {}
    req["params"]["filter"]["name"] = name
    req["id"] = 1
    
    headers = {}
    headers["Authorization"] = f"Bearer {self.TOKEN}"
    headers["Content-Type"] =  "application/json-rpc"
    
    resp = requests.post(self.API_ENDPOINT, json=req, headers=headers)
    
    respdata = resp.json()
      
    existing_group_id = ""
    
    if "error" in [a for a in respdata.keys()]:
      if "message" in [a for a in respdata["error"].keys()]:
        print(respdata["error"]["message"])
      if "data" in [a for a in respdata["error"].keys()]:
        print(respdata["error"]["data"])
    else:
      if len(respdata["result"]) > 0:
        existing_group_id = respdata["result"][0][ifield]
        print(f"Found {itype} {name} with id {existing_group_id}")
        
    return existing_group_id
