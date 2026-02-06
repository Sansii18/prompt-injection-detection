import requests
import sys

API = 'http://127.0.0.1:5000/detect'

if __name__ == '__main__':
    if len(sys.argv) > 1:
        prompt = ' '.join(sys.argv[1:])
    else:
        prompt = input('Enter prompt: ').strip()
    if not prompt:
        print('No prompt provided.')
        sys.exit(1)
    r = requests.post(API, json={'prompt': prompt})
    try:
        print(r.json())
    except Exception:
        print(r.text)
