
def parse_item(data, topic : str, item : str):
    json_obj = parse_json_object(data, topic)
    if json_obj is not None:
        item_value = parse_json_object(json_obj, item)
        if item_value is not None:
            return {"result": item_value}

    return {"result": "Not found"}

def parse_topic(data, topic : str):
    json_obj = parse_json_object(data, topic)
    if json_obj is not None:
        return json_obj
    return {"result": "Not found"}

def parse_json_object(json_obj, key_value: str):
    for key, value in json_obj.items():
        if key == key_value:
            return value
    return None