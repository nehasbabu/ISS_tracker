import requests
from datetime import datetime
import smtplib
import time
MY_LAT =* # Your latitude
MY_LONG = * # Your longitude
response = requests.get(url="http://api.open-notify.org/iss-now.json")
response.raise_for_status()
data = response.json()
iss_latitude = float(data["iss_position"]["latitude"])
iss_longitude = float(data["iss_position"]["longitude"])
diff_lat=MY_LAT-iss_latitude
diff_lng=MY_LONG-iss_longitude
parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted": 0,
}
response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])
time_now = datetime.now()
hr=time_now.hour
if -5<=diff_lat<=5 and -5<=diff_lng<=5:
    if sunset<=hr<=sunrise:
        while True:
            time.sleep(60)
            email="*"
            password="*"
            with smtplib.SMTP("smtp.gmail.com", port=587) as meso:
                meso.starttls()
                meso.login(user=email,password=password)
                meso.sendmail(
                    from_addr=email,
                    to_addrs="*",
                    msg="Subject:Look Up👆\n\nThe ISS is above you in the sky."
                )
