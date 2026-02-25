#!/usr/bin/env python3
import os
import platform
import subprocess
import shutil
from datetime import datetime

def get_cpu_info():
    try:
        with open('/proc/cpuinfo', 'r') as f:
            lines = f.readlines()
            model_name = None
            cores = 0
            for line in lines:
                if line.startswith('model name'):
                    model_name = line.split(':')[1].strip()
                if line.startswith('processor'):
                    cores += 1
            return {'model': model_name or 'Unknown', 'cores': cores}
    except Exception:
        return {'model': 'Unknown', 'cores': 'Unknown'}

def get_memory_info():
    try:
        with open('/proc/meminfo', 'r') as f:
            lines = f.readlines()
            total = 0
            available = 0
            for line in lines:
                if line.startswith('MemTotal'):
                    total = int(line.split()[1]) // 1024
                if line.startswith('MemAvailable'):
                    available = int(line.split()[1]) // 1024
            used = total - available
            return {'total': f"{total} MB", 'used': f"{used} MB", 'available': f"{available} MB"}
    except Exception:
        return {'total': 'Unknown', 'used': 'Unknown', 'available': 'Unknown'}

def get_disk_info():
    try:
        result = subprocess.run(['df', '-h', '/'], capture_output=True, text=True)
        lines = result.stdout.strip().split('\n')
        if len(lines) >= 2:
            parts = lines[1].split()
            return {
                'total': parts[1],
                'used': parts[2],
                'available': parts[3],
                'usage': parts[4]
            }
    except Exception:
        pass
    return {'total': 'Unknown', 'used': 'Unknown', 'available': 'Unknown', 'usage': 'Unknown'}

def get_uptime():
    try:
        result = subprocess.run(['uptime', '-p'], capture_output=True, text=True)
        return result.stdout.strip().replace('up ', '')
    except Exception:
        return 'Unknown'

def get_hostname():
    try:
        result = subprocess.run(['hostname'], capture_output=True, text=True)
        hostname = result.stdout.strip()
        if hostname:
            return hostname
    except Exception:
        pass
    try:
        with open('/etc/hostname', 'r') as f:
            hostname = f.read().strip()
            if hostname:
                return hostname
    except Exception:
        pass
    return platform.node() or 'Unknown'

def get_os_info():
    try:
        with open('/etc/os-release', 'r') as f:
            lines = f.readlines()
            info = {}
            for line in lines:
                if '=' in line:
                    key, value = line.strip().split('=', 1)
                    info[key] = value.strip('"')
            return {
                'name': info.get('NAME', 'Unknown'),
                'version': info.get('VERSION', 'Unknown'),
                'id': info.get('ID', 'Unknown')
            }
    except Exception:
        return {'name': 'Unknown', 'version': 'Unknown', 'id': 'Unknown'}

def get_kernel_version():
    return platform.release()

def get_load_average():
    try:
        with open('/proc/loadavg', 'r') as f:
            parts = f.read().split()
            return {'1min': parts[0], '5min': parts[1], '15min': parts[2]}
    except Exception:
        return {'1min': 'Unknown', '5min': 'Unknown', '15min': 'Unknown'}

def get_network_info():
    interfaces = []
    try:
        result = subprocess.run(['ip', '-br', 'addr'], capture_output=True, text=True)
        for line in result.stdout.strip().split('\n'):
            if line:
                parts = line.split()
                if len(parts) >= 2:
                    name = parts[0]
                    if name != 'lo':
                        ip = parts[2].split('/')[0] if len(parts) > 2 else 'N/A'
                        interfaces.append({'name': name, 'ip': ip})
    except Exception:
        pass
    return interfaces

def get_gpu_info():
    try:
        if shutil.which('lspci'):
            result = subprocess.run(['lspci'], capture_output=True, text=True)
            gpus = []
            for line in result.stdout.split('\n'):
                if 'VGA' in line or '3D' in line:
                    gpus.append(line.split(':')[-1].strip())
            return gpus if gpus else ['No GPU detected']
    except Exception:
        pass
    return ['Unknown']

def get_logged_users():
    try:
        result = subprocess.run(['who'], capture_output=True, text=True)
        users = []
        for line in result.stdout.strip().split('\n'):
            if line:
                parts = line.split()
                if parts:
                    users.append(parts[0])
        return list(set(users)) if users else ['No users logged in']
    except Exception:
        return ['Unknown']

def print_section(title):
    print(f"\n{'='*50}")
    print(f"  {title}")
    print('='*50)

def print_info(label, value):
    print(f"  {label:20}: {value}")

def main():
    os.system('clear')
    
    print("\n" + "="*50)
    print("       LINUX SYSTEM INFORMATION")
    print("="*50)
    print(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    print_section("SYSTEM")
    os_info = get_os_info()
    print_info("Hostname", get_hostname())
    print_info("OS", os_info['name'])
    print_info("Version", os_info['version'])
    print_info("Kernel", get_kernel_version())
    print_info("Architecture", platform.machine())
    print_info("Uptime", get_uptime())
    
    print_section("CPU")
    cpu = get_cpu_info()
    print_info("Model", cpu['model'])
    print_info("Cores", cpu['cores'])
    load = get_load_average()
    print_info("Load Average", f"{load['1min']}, {load['5min']}, {load['15min']}")
    
    print_section("MEMORY")
    mem = get_memory_info()
    print_info("Total", mem['total'])
    print_info("Used", mem['used'])
    print_info("Available", mem['available'])
    
    print_section("DISK (/)")
    disk = get_disk_info()
    print_info("Total", disk['total'])
    print_info("Used", disk['used'])
    print_info("Available", disk['available'])
    print_info("Usage", disk['usage'])
    
    print_section("GPU")
    for gpu in get_gpu_info():
        print_info("Device", gpu)
    
    print_section("NETWORK")
    for iface in get_network_info():
        print_info(iface['name'], iface['ip'])
    
    print_section("USERS")
    for user in get_logged_users():
        print_info("User", user)
    
    print("\n" + "="*50 + "\n")

if __name__ == "__main__":
    main()