import random
import datetime

def random_heart_rate() -> int:
    """Generates a random heart rate between 60 and 100 bpm.
    
    Returns:
        int: A random heart rate value.
    """
    return random.randint(60, 100)

def random_sleep_quality() -> str:
    """Generates a random sleep quality rating.
    
    Returns:
        str: A random sleep quality rating.
    """

    qualities = ["Poor", "Fair", "Good", "Very Good", "Excellent"]
    return random.choice(qualities)

def random_water_intake() -> str:
    """Generates a random water intake amount.
    
    Returns:
        str: A random water intake amount.
    """

    amounts = ["1 liter", "1.5 liters", "2 liters", "2.5 liters", "3 liters"]
    return random.choice(amounts)

def get_wearables_data_tool() -> dict:
    """Fetches wearables data for the user.
    
    Returns:
        dict: A dictionary containing the wearables data.
    """
    # Placeholder implementation - in a real scenario, this would fetch data from wearables API
    wearables_data = {
        "device_type": "Smartwatch",
        "steps": random.randint(300, 15000),
        "heart_rate": f"{random_heart_rate()} bpm",
        "sleep_quality": random_sleep_quality(),
        "water_intake": random_water_intake(),
        "last_sync": datetime.datetime.now().isoformat()
    }

    return wearables_data