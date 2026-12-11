import json
raw = 'Sure! {"label": "BILLING", "confidence": 0.9}'
movies = '{"Name": "IronMan", "Author": "Marvel"}'
cartoons = '{"Name": "Tom and Jerry", "Favourite": "Mickey Mouse"}'
try:
    data = json.loads(raw[raw.index("{"):])
    print(data["label"])
except (ValueError, KeyError) as e:
    print("bad output:", e)
try:
        dataM = json.loads(movies[movies.index("{"):])
        print(dataM["Author"])
except (ValueError, KeyError) as e:
        print("bad output:", e)
try:
        dataC = json.loads(cartoons[cartoons.index("{"):])
        print(dataC["Favourite"])
except (ValueError, KeyError) as e:
        print("bad output:", e)