import psutil

def get_resource_usage():
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    net = psutil.net_io_counters()
    return {'cpu': cpu, 'ram': ram, 'net_sent': net.bytes_sent, 'net_recv': net.bytes_recv} 