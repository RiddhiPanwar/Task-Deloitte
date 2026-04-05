import json
from datetime import datetime


# Convert ISO timestamp → milliseconds
def convert_to_millis(iso_time):
    dt = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
    return int(dt.timestamp() * 1000)


# Format 1 → Target format
def convertFromFormat1(jsonObject):
    return {
        "deviceID": jsonObject["deviceID"],
        "deviceType": jsonObject["deviceType"],
        "timestamp": jsonObject["timestamp"],
        "location": jsonObject["location"],
        "operationStatus": jsonObject["operationStatus"],
        "temp": jsonObject["temp"]
    }


# Format 2 → Target format
def convertFromFormat2(jsonObject):
    return {
        "deviceID": jsonObject["device"]["id"],
        "deviceType": jsonObject["device"]["type"],
        "timestamp": convert_to_millis(jsonObject["timestamp"]),
        "location": jsonObject["country"] + "/" + jsonObject["city"] + "/" + jsonObject["area"] + "/" + jsonObject["factory"] + "/" + jsonObject["section"],
        "operationStatus": jsonObject["data"]["status"],
        "temp": jsonObject["data"]["temperature"]
    }


# ---------------------------
# TEST RUN (already provided in most starter files)
# ---------------------------

def main():
    with open('data-1.json', encoding='utf-8') as f:
        data1 = json.load(f)

    with open('data-2.json', encoding='utf-8') as f:
        data2 = json.load(f)

    result1 = convertFromFormat1(data1)
    result2 = convertFromFormat2(data2)

    print("Result from Format 1:")
    print(result1)

    print("\nResult from Format 2:")
    print(result2)


if __name__ == "__main__":
    main()