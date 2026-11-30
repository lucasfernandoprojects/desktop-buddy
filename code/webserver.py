import time
import network
import socket

HTML = '''<!DOCTYPE html>
<html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>Robot Control</title>
<style>
body { background:#181818; color:white; font-family:Arial,sans-serif; text-align:center; margin:0; padding:20px; }
h1 { margin-bottom:15px; }
.grid { display:grid; grid-template-columns:90px 90px 90px; grid-template-rows:90px 90px 90px; gap:10px; justify-content:center; }
button { font-size:20px; font-weight:bold; border-radius:18px; border:none; background:#444; color:white; touch-action:none; user-select:none; -webkit-user-select:none; }
button:active { background:#777; }
.stop-indicator { width:90px; height:90px; border-radius:50%; background:#a33; justify-self:center; align-self:center; }
p { color:#aaa; }
</style></head><body>
<h1>Robot Control</h1>
<div class="grid"><div></div><button id="up">UP</button><div></div>
<button id="left">LEFT</button><div class="stop-indicator" aria-label="Stop indicator"></div><button id="right">RIGHT</button>
<div></div><button id="down">DOWN</button><div></div></div><p>Hold a direction to move.</p>
<script>
let currentDirection=null, heartbeat=null;
function send(command){fetch('/drive?dir='+command,{cache:'no-store',keepalive:true}).catch(function(){});}
function startMoving(direction){if(currentDirection===direction)return;currentDirection=direction;send(direction);if(heartbeat)clearInterval(heartbeat);heartbeat=setInterval(function(){if(currentDirection)send(currentDirection);},150);}
function stopMoving(){if(heartbeat){clearInterval(heartbeat);heartbeat=null;}currentDirection=null;send('stop');}
function bindButton(id,direction){const b=document.getElementById(id);b.addEventListener('pointerdown',function(e){e.preventDefault();startMoving(direction);});b.addEventListener('pointerup',function(e){e.preventDefault();stopMoving();});b.addEventListener('pointerleave',stopMoving);b.addEventListener('pointercancel',stopMoving);}
bindButton('up','forward');bindButton('down','backward');bindButton('left','left');bindButton('right','right');
window.addEventListener('blur',stopMoving);document.addEventListener('visibilitychange',function(){if(document.hidden)stopMoving();});
</script></body></html>'''

class WebServer:
    def __init__(self, ssid):
        self.ssid=ssid; self.ap=None; self.server=None; self.action=None
        self.last_command_time=0; self.timeout=0.45
    def start(self):
        self.ap=network.WLAN(network.AP_IF); self.ap.active(True)
        try: self.ap.config(essid=self.ssid, authmode=network.AUTH_OPEN)
        except Exception:
            try: self.ap.config(ssid=self.ssid, authmode=network.AUTH_OPEN)
            except Exception: self.ap.config(essid=self.ssid)
        while not self.ap.active(): time.sleep(0.1)
        self.server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        self.server.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
        self.server.bind(('0.0.0.0',80)); self.server.listen(2); self.server.setblocking(False)
        self.action=None; self.last_command_time=0
    def poll(self):
        if self.server is None: return None
        try: client,addr=self.server.accept()
        except OSError: client=None
        if client is not None:
            try:
                client.settimeout(0.08); request=client.recv(512)
                if request:
                    parts=request.decode('utf-8','ignore').split('\r\n')[0].split()
                    path=parts[1] if len(parts)>=2 else '/'
                    if path.startswith('/drive?'):
                        command=None
                        for candidate in ('forward','backward','left','right','stop'):
                            if 'dir='+candidate in path: command=candidate; break
                        if command=='stop': self.action=None; self.last_command_time=0
                        elif command is not None: self.action=command; self.last_command_time=time.time()
                        response='HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nConnection: close\r\n\r\nOK'
                    else:
                        response='HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\nConnection: close\r\n\r\n'+HTML
                    client.send(response.encode())
            except Exception as e: print('Web request error:',e)
            finally:
                try: client.close()
                except Exception: pass
        if self.action is not None and time.time()-self.last_command_time>self.timeout: self.action=None
        return self.action
    def stop(self):
        self.action=None; self.last_command_time=0
        try:
            if self.server: self.server.close()
        except Exception: pass
        self.server=None
        try:
            if self.ap: self.ap.active(False)
        except Exception: pass
        self.ap=None
