from tinydb import TinyDB
db = TinyDB('kayitlar.json')
db.insert({'olay': 'test_tetik', 'durum': 'ok'})
print('Kayitlar:', db.all())
