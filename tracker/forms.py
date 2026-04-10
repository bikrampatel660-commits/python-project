from django.shortcuts import render, redirect
from .mongodb import water_collection
from bson.objectid import ObjectId

def index(request):

    if request.method == "POST":
        date = request.POST.get("date")
        house = request.POST.get("house")
        water_used = request.POST.get("water_used")

        data = {
            "date": date,
            "house": house,
            "water_used": float(water_used)
        }

        water_collection.insert_one(data)
        return redirect("/")

    entries = list(water_collection.find())

    return render(request, "tracker/index.html", {
        "entries": entries
    })


def delete_entry(request, entry_id):
    water_collection.delete_one({"_id": ObjectId(entry_id)})
    return redirect("/")