# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from jsonrpc import ServiceProxy
access = ServiceProxy("http://127.0.0.1:12341")
pwd = raw_input("Enter wallet passphrase: ")
access.walletpassphrase(pwd, 60)
