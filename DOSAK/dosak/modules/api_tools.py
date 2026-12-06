import requests
import time

def ping_url(args):

    url = args.url
    timeout = args.timeout

    try:

        start_time = time.time()
        response = requests.get(url, timeout=timeout)
        latency_ms = (time.time() - start_time) * 1000
        
        if response.status_code == 200:
            return True, f"URL {url} is UP (Status: 200, Latency: {latency_ms:.1f}ms)"
        else:
            return False, f"URL {url} returned Status {response.status_code}"
            
    except requests.exceptions.Timeout:
        return False, f"URL {url} timed out after {timeout} seconds"
    except requests.exceptions.ConnectionError:
        return False, f"URL {url} failed to connect (DNS or refused)"
    except requests.exceptions.RequestException as e:
        return False, f"URL {url} error: {e}"