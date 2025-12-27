from bson import ObjectId

def convert_objectid(document):
    if not document:
        return document

    if isinstance(document, list):
        return [convert_objectid(doc) for doc in document]

    if isinstance(document, dict):
        new_doc = {}
        for key, value in document.items():
            if isinstance(value, ObjectId):
                new_doc[key] = str(value)
            else:
                new_doc[key] = value
        return new_doc

    return document
