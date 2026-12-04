# zabbix-cert-expiring-check

## Configuration
1. Run `make config` to specify monitoring hosts and zabbix config  
2. Run `make install` to install template and create hosts on Zabbix instance (via API)    
3. Run `sudo make addcheck` to install the webcertcheck.sh script (MUST RUN FROM ZABBIX SERVER)  
4. Run `make addhost` to add additional monitoring hosts (must re-run `make install`)  

NOTE:  If one of your hosts runs HTTPS on a port other than 443 you can modify the value of inherited the `{$SSLPORT}` macro  \
  
Tested with Zabbix 7.4
