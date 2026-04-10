from pymongo import MongoClient

# connect to MongoDB server
client = MongoClient("mongodb://localhost:27017/")

# create database
db = client["smart_water_tracker"]

# create collection
water_collection = db["water_usage"]