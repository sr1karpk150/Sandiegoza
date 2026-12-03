from pathlib import Path
from io import BytesIO
from urllib.parse import quote
import requests
from PIL import Image

FILES = {
    'coast': 'La Jolla Cove, San Diego.jpg',
    'coronado': 'Coronado beach.jpg',
    'balboa': 'Balboa Park, San Diego.jpg',
    'midway': 'San Diego harbour USS Midway and other active aircraft carrier.JPG',
    'cabrillo': 'Cabrillo National Monument and Lighthouse.jpg',
}
out = Path('photo-source')
out.mkdir(exist_ok=True)
for label, filename in FILES.items():
    url = 'https://commons.wikimedia.org/wiki/Special:FilePath/' + quote(filename, safe='') + '?width=960'
    response = requests.get(url, timeout=40, headers={'User-Agent': 'Sandiegoza travel page/1.0 (educational photo credit)'})
    response.raise_for_status()
    image = Image.open(BytesIO(response.content)).convert('RGB')
    image.thumbnail((1600, 1100))
    image.save(out / f'{label}.webp', 'WEBP', quality=79, method=6)
    print(label, image.size, (out / f'{label}.webp').stat().st_size)
