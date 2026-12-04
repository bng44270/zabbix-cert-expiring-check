from tmp.config import sslMonitorHosts, zabbixUrl, zabbixUsername, zabbixPass
from lib.zabbix import ZabbixConfig

api = ZabbixConfig(zabbixUrl,zabbixUsername,zabbixPass)

api.import_config_from_file("json","ssl_check_template.json",{"templates":{"createMissing":True,"updateExisting":True},"triggers":{"createMissing":True,"updateExisting":True},"items":{"createMissing":True,"updateExisting":True}})

templateid = api.exists_item("template","templateid","SSL Checking")

hostgroup = api.exists_item("hostgroup","groupid","SSL Checks")
if not hostgroup:
  hostgroup = api.create_functional_group("hostgroup","SSL Checks")

for this_site in sslMonitorHosts:
  if not api.exists_host(this_site):
    api.create_noif_host(this_site,hostgroup,templateid)
