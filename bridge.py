import psutil
import json
import http.server
import socketserver
import subprocess
import time

# ABSOLUTE FIDELITY BRIDGE V3.1 - POWERSHELL BACKED
# Replaces broken WMIC calls with modern CIM / PowerShell commands

def run_ps(cmd):
    try:
        full_cmd = f'powershell -ExecutionPolicy Bypass -Command "{cmd}"'
        res = subprocess.check_output(full_cmd, shell=True).decode().strip()
        return res
    except: return ""

class TelemetryHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/stats':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            # 1. Motherboard
            mb = run_ps("(Get-CimInstance Win32_BaseBoard).Manufacturer + ' ' + (Get-CimInstance Win32_BaseBoard).Product")
            if not mb: mb = "SYSTEM_BOARD_UPLINK"
            
            # 2. GPU (Filtering for Dedicated)
            gpu_list = run_ps("(Get-CimInstance Win32_VideoController).Name")
            gpus = [g.strip() for g in gpu_list.split('\n') if g.strip()]
            dedicated = [g for g in gpus if any(x in g.upper() for x in ["NVIDIA", "AMD", "RTX", "GTX", "RADEON"])]
            gpu = dedicated[0] if dedicated else (gpus[0] if gpus else "SYSTEM_RENDERER")

            # 3. Connection (Robust Ethernet Detection)
            conn = "SCANNING"
            try:
                # Find the active interface with the lowest metric or specifically look for Ethernet
                if_stats = psutil.net_if_stats()
                active_if = [n for n, s in if_stats.items() if s.isup and n.lower() != 'loopback']
                for name in active_if:
                    if any(x in name.lower() for x in ["ethernet", "lan", "realtek", "intel"]):
                        if "wi-fi" not in name.lower() and "wlan" not in name.lower():
                            conn = "ETHERNET"
                            break
                if conn == "SCANNING" and any("wi-fi" in n.lower() or "wlan" in n.lower() for n in active_if):
                    conn = "WIFI"
            except: pass

            # 4. CPU & RAM
            cpu_load = psutil.cpu_percent()
            mem = psutil.virtual_memory()
            
            # 5. Traffic (Accurate bps)
            n1 = psutil.net_io_counters()
            time.sleep(0.1)
            n2 = psutil.net_io_counters()
            in_bps = (n2.bytes_recv - n1.bytes_recv) * 8 * 10 
            out_bps = (n2.bytes_sent - n1.bytes_sent) * 8 * 10
            
            stats = {
                "motherboard": mb.upper(),
                "gpu": gpu.upper(),
                "cpu_load": cpu_load,
                "mem_total_gb": round(mem.total / (1024**3)),
                "mem_used_mb": round(mem.used / (1024**2)),
                "net_in_mbps": round(in_bps / 1048576, 2),
                "net_out_mbps": round(out_bps / 1048576, 2),
                "os": "WINDOWS_11_STATION",
                "cores": psutil.cpu_count(logical=True),
                "connection": conn
            }
            self.wfile.write(json.dumps(stats).encode())
        else:
            self.send_error(404)

PORT = 5050
print(f"[*] Delta War Room PRO BRIDGE 3.1 active on port {PORT}")
socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("", PORT), TelemetryHandler) as httpd:
    httpd.serve_forever()
