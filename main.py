# pip install pymongo
# pip install pydantic
from bson import ObjectId  # bson = binary json
from pymongo import MongoClient
from pymongo.collection import Collection, Cursor
from pydantic import BaseModel
from typing import Optional, List, Dict


class Beverage(BaseModel):
    type: str = "beverage"
    name: str
    volume_ml: Optional[int]
    ingredients: Optional[List[str]]
    nutrition: Optional[Dict]
    tags: Optional[dict] = None


class Shoes(BaseModel):
    type: str = "shoes"
    name: str
    sizes: Optional[List[int]]
    materials: Optional[List[str]]
    waterproof: Optional[bool]


class Clothing(BaseModel):
    type: str = "clothing"
    name: str
    fabric: Optional[str]
    color: Optional[str]
    fit: Optional[str]


try:
    # local database host. Install MongoDB Compass to fetch it
    uri = "mongodb://localhost:27017/"
    client = MongoClient(uri)

    # My database is called demo
    database = client["demo"]

    # I have several collections. One of them is called products.
    collection = database["products"]

    # CRUD

    # Create a new shoe. We have a flexible structure. Lists and dictionaries are ok. No migrations are needed when we make changes to our model
    # shoe_1 = Shoes(
    #     name="Adidas",
    #     sizes=[10,11, 40, 41, 42],
    #     materials=["Cotton", "Rubber"],
    #     waterproof=False
    # )

    # We create a dictionary of our object using object.model_dump()
    # mongodb requires documents to be json/dictionaries
    # collection.insert_one(shoe_1.model_dump())

    # Read
    # in SQL: SELECT * FROM ... WHERE = ...
    # in mongodb we use filters with dictionaries: filter = {"type": "beverage"}
    results = collection.find(
        {"type": {"$regex": "Beverage", "$options": "i"}}
    )  # $regex and $options are used to make case-insensitive search

    # When we use find we get a Cursor object. We have to loop over the cursor to print.
    for result in results:
        print(result)

    # find one gives a document
    result = collection.find_one({"name": "Coca Cola Cherry"})

    if result:
        # we print using bracket notation to find individual fields
        print(result["name"])

    
    # Update
    # Updating is harder in MongoDB than in sql. Check the bottom of this file to view some examples of how to do updates.

    # collection.update_one({"_id": ObjectId("some_id")}, {"$set": {"available": True}})
    # Delete
    collection.delete_one({"_id": ObjectId("6937e01070ef3cc0680bd229")})

    client.close()

except Exception as e:
    raise Exception("The following error occurred: ", e)


"""

Querying:
Mycket är baserat på Javascript-syntax så all filtrering använder sig av dollartecknet och js-objekt.

Vanliga filtertyper:

**Equality and inequality**
- `$eq`: equals a value
- `$ne`: not equal to a value

**Comparison operators**
- `$gt`: greater than
- `$gte`: greater than or equal
- `$lt`: less than
- `$lte`: less than or equal

**Logical operators**
- `$and`: combine multiple conditions, all must be true
- `$or`: combine multiple conditions, at least one must be true
- `$not`: negate a condition
- `$nor`: none of the conditions should be true

**Element operators**

- `$exists`: check if a field exists
- `$type`: match field type

**Array operators**
- `$in`: field value is in a list of values
- `$nin`: field value is not in a list of values
- `$all`: array contains all specified elements
- `$size`: array has a specific length
- `$elemMatch`: match array elements with conditions

**String operators**
- `$regex`: match string using a regular expression

**Update-related operators** (often used with filters in `update` queries)
- `$set`, `$unset`, `$inc`, `$push`, `$pull`, `$addToSet`

Exempel på användning:

```Python
"""
# $eq = equals
# $ne = not equals
"""
# Find beverages with name "Coca Cola Cherry"
collection.find({"name": {"$eq": "Coca Cola Cherry"}})

# Find beverages not named "Coca Cola Cherry"
collection.find({"name": {"$ne": "Coca Cola Cherry"}})

"""
# $gt = greater than (>)
# $gte = greater than equals (>=)
# $lt = less than (<)
# $lte = less than equals (<=)
"""

# Beverages released after 2020
collection.find({"release_year": {"$gt": 2020}})

# Beverages released in 2025 or later
collection.find({"release_year": {"$gte": 2025}})

# Beverages released before 2025
collection.find({"release_year": {"$lt": 2025}})

# Beverages released in 2020 or earlier
collection.find({"release_year": {"$lte": 2020}})

# Beverages with volume > 300 AND release year > 2020
collection.find({"$and": [{"volume_ml": {"$gt": 300}}, {"release_year": {"$gt": 2020}}]})

# Beverages with volume > 300 OR release year > 2020
collection.find({"$or": [{"volume_ml": {"$gt": 300}}, {"release_year": {"$gt": 2020}}]})

# Beverages not named "Coca Cola Cherry"
collection.find({"name": {"$not": {"$eq": "Coca Cola Cherry"}}})

# Beverages with neither 330 ml volume nor released in 2025
collection.find({"$nor": [{"volume_ml": 330}, {"release_year": 2025}]})


# Beverages that have a 'nutrition' field
collection.find({"nutrition": {"$exists": True}})

# Beverages where 'volume_ml' is an integer
collection.find({"volume_ml": {"$type": "int"}})

# Shoes available in size 42
collection.find({"sizes": {"$in": [42]}})

# Shoes NOT available in sizes 29 or 30
collection.find({"sizes": {"$nin": [29, 30]}})

# Shoes containing both "Vandring" and "Friluft" categories
collection.find({"categories": {"$all": ["Vandring", "Friluft"]}})

# Shoes that have exactly 8 sizes
collection.find({"sizes": {"$size": 8}})

# Shoes that have a size >= 40 (using $elemMatch)
collection.find({"sizes": {"$elemMatch": {"$gte": 40}}})

"""
# $regex = pattern search in strings
# $options : "i" = case-insensitive search
"""
# Shoes with category containing "friluft" (case-insensitive)
collection.find({"categories": {"$regex": "friluft", "$options": "i"}})



*****UPDATE*****
Update related filtering

from bson import ObjectId

# Set a new field 'available' to True for a specific beverage
collection.update_one({"_id": ObjectId("some_id")}, {"$set": {"available": True}})

# Remove the 'nutrition' field from a beverage
collection.update_one({"_id": ObjectId("some_id")}, {"$unset": {"nutrition": ""}})

# Increment volume_ml by 50 for a beverage
collection.update_one({"_id": ObjectId("some_id")}, {"$inc": {"volume_ml": 50}})

# Add "Sugar-Free" to sales_tags array
collection.update_one({"_id": ObjectId("some_id")}, {"$push": {"sales_tags": "Sugar-Free"}})

# Remove "Sugar-Free" from sales_tags array
collection.update_one({"_id": ObjectId("some_id")}, {"$pull": {"sales_tags": "Sugar-Free"}})

# Add "Limited Edition" to sales_tags only if it doesn't exist
collection.update_one({"_id": ObjectId("some_id")}, {"$addToSet": {"sales_tags": "Limited Edition"}})

"""
