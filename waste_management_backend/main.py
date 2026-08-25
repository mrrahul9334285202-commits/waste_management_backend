from fastapi import FastAPI
from pydantic import BaseModel
import json
from pathlib import Path

app = FastAPI()

vehicles_data = r"D:\Python\waste_management_backend\vehicles.json"


class VehicleLocation(BaseModel):
    vehicle_id: str
    latitude: float
    longitude: float
    speed: float
    timestamp: str


# Function to read data from JSON file
def read_vehicles():
    if not vehicles_data.exists():
        return {}

    with open(vehicles_data, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return {}


# Function to save data to JSON file
def save_vehicles(data):
    with open(vehicles_data, "w") as file:
        json.dump(data, file, indent=4)


@app.get("/")
def home():
    return {"message": "Smart Waste Backend is running"}


# Receive and store vehicle location
@app.post("/update-location")
def update_location(vehicle: VehicleLocation):

    vehicles = read_vehicles()

    vehicles[vehicle.vehicle_id] = vehicle.model_dump()

    save_vehicles(vehicles)

    return {
        "message": "Vehicle location saved successfully",
        "data": vehicle
    }


# Get one vehicle's location
@app.get("/vehicle/{vehicle_id}")
def get_vehicle(vehicle_id: str):

    vehicles = read_vehicles()

    if vehicle_id not in vehicles:
        return {"message": "Vehicle not found"}

    return vehicles[vehicle_id]


# Get all vehicles
@app.get("/vehicles")
def get_all_vehicles():
    return read_vehicles()