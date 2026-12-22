import argparse,zipfile
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument("archive"); a=p.parse_args()
with zipfile.ZipFile(a.archive) as z:
    for name,folder in [('listings.csv', 'data'), ('Murillo_Bernie_Airbnb_Dashboard.twbx', 'private'), ('Murillo_Bernie_Airbnb_Story.twbx', 'private')]:
        target=Path(folder)/name
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(z.read("Fall Semester 2025/"+name))
        print(target)
