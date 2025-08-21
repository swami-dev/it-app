import requests
import xml.etree.ElementTree as ET
import urllib3
urllib3.disable_warnings()

FIREWALL_IP = "192.168.2.1"
USERNAME = "apiadmin"
PASSWORD = "your_password"

xml_payload = f"""
<Request>
  <Login>
    <Username>{USERNAME}</Username>
    <Password>{PASSWORD}</Password>
  </Login>
  <Get>
    <DHCPLease></DHCPLease>
  </Get>
</Request>
"""

headers = {'Content-Type': 'application/xml'}

response = requests.post(
    f"https://{FIREWALL_IP}:4444/webconsole/APIController",
    headers=headers,
    data=xml_payload,
    verify=False  # disable SSL cert verification
)

print(response.text)
