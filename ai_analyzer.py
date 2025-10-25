import requests
import os
from openai import OpenAI
from dotenv import load_dotenv

# Load .env file for API key
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ✅ Get latest IoT data from ThingSpeak
def get_latest_data(channel_id, read_api_key):
    url = f"https://api.thingspeak.com/channels/{channel_id}/feeds/last.json?api_key={read_api_key}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        print("✅ Data fetched successfully:", data)
        return data
    except requests.exceptions.JSONDecodeError:
        print("❌ Error: Invalid JSON received from ThingSpeak.")
        return {}
    except requests.exceptions.RequestException as e:
        print(f"❌ Network or API error: {e}")
        return {}

# ✅ Analyze IoT data + user symptoms using OpenAI
def analyze_data(data, symptoms):
    try:
        # Convert IoT data into readable form
        sensor_summary = "\n".join([f"{key}: {value}" for key, value in data.items() if 'field' in key])

        prompt = f"""
        The following are real-time menstrual health sensor readings:
        {sensor_summary}

        The user reports these symptoms: {symptoms}

        Analyze this data and give personalized health advice in simple language.
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful AI health assistant."},
                {"role": "user", "content": prompt}
            ]
        )

        advice = response.choices[0].message.content.strip()
        print("✅ AI analysis generated successfully.")
        return advice

    except Exception as e:
        print(f"❌ Error in analyze_data: {e}")
        return "An error occurred while analyzing the data."



