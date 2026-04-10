from django.shortcuts import render, redirect
from .mongodb import water_collection
from bson.objectid import ObjectId

PRICE_PER_LITER = 2
WATER_LIMIT = 300


def index(request):

    if request.method == "POST":
        date = request.POST.get("date")
        house = request.POST.get("house")
        water_used = float(request.POST.get("water_used"))

        water_collection.insert_one({
            "date": date,
            "house": house,
            "water_used": water_used
        })

        return redirect("/")

    entries = list(water_collection.find())

    total_water = 0

    for e in entries:
        e["id"] = str(e["_id"])
        e["water_used"] = float(e["water_used"])
        total_water += e["water_used"]

    estimated_bill = total_water * PRICE_PER_LITER

    alert_message = None
    if total_water > WATER_LIMIT:
        alert_message = "⚠ Water usage exceeded safe limit!"

    context = {
        "entries": entries,
        "total_water": total_water,
        "estimated_bill": estimated_bill,
        "alert_message": alert_message
    }

    return render(request, "tracker/index.html", context)


def delete_entry(request, entry_id):
    water_collection.delete_one({"_id": ObjectId(entry_id)})
    return redirect("/")