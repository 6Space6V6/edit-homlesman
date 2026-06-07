# ORIGINAL CREATOR: Luca Garofalo (Lucksi)
# AUTHOR: Luca Garofalo (Lucksi)
# Copyright (C) 2021-2023 Lucksi <lukege287@gmail.com>
# License: GNU General Public License v3.0

import phonenumbers
import MrHolmes as holmes
import json
import urllib.request
from phonenumbers import carrier
from phonenumbers import geocoder
from phonenumbers import timezone
from Core.Support import Font
from Core.Support import Language
from Core.Support import Map
from time import sleep

filename = Language.Translation.Get_Language()


class Phony:

    @staticmethod
    def Get_GeoLocation(zone, param1, param2, jsonfile, num, Type):
        url_link = f"https://nominatim.openstreetmap.org/search.php?q={zone}&format=json"

        print(Font.Color.GREEN + "\n[+]" + Font.Color.WHITE +
              Language.Translation.Translate_Language(filename, "Phone", "Geo", "None").format(num))
        sleep(2)
        print("URL:", url_link)  # Debug URL

        req = urllib.request.Request(
            url_link,
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        )

        try:
            with urllib.request.urlopen(req) as response:
                Reader = response.read()
                parser = json.loads(Reader)
                if not parser:
                    raise ValueError("No geolocation found for the zone.")
                Lat = parser[0]["lat"]
                Lon = parser[0]["lon"]
                data = {
                    "Geolocation": {
                        "Latitude": Lat,
                        "Longitude": Lon
                    }
                }
                print(Font.Color.YELLOW + "[v]" + Font.Color.WHITE +
                      f"LATITUDE: {Lat}")
                sleep(2)
                print(Font.Color.YELLOW + "[v]" + Font.Color.WHITE +
                      f"LONGITUDE: {Lon}")
                sleep(2)
                print(Font.Color.YELLOW + "[v]" + Font.Color.WHITE +
                      f"GOOGLE MAPS LINK: https://www.google.it/maps/place/{Lat},{Lon}")

                with open(jsonfile, "a", encoding="utf-8") as datafile:
                    json.dump(data, datafile, ensure_ascii=False, indent=4)

                Map.Creation.mapPhone(jsonfile, Lat, Lon, num, Type)

        except Exception as e:
            print(Font.Color.RED + "\n[!]" + Font.Color.WHITE +
                  Language.Translation.Translate_Language(filename, "Phone", "NoGeo", "None") + str(e))
            pass

    @staticmethod
    def Number(num, report, code, Mode, Type, username):
        phoneList = []
        print(Font.Color.GREEN +
              "\n[+]" + Font.Color.WHITE + Language.Translation.Translate_Language(filename, "Phone", "Scan", "None").format(num))
        sleep(4)
        FormattedPhoneNumber = "+" + num
        try:
            Phone = phonenumbers.parse(FormattedPhoneNumber, None)
        except Exception:
            input(Font.Color.RED + "\n[!]" + Font.Color.WHITE +
                  Language.Translation.Translate_Language(filename, "Phone", "NotFound2", "None"))
            holmes.Main.Menu(Mode)
            return None

        if not phonenumbers.is_valid_number(Phone):
            reality = Language.Translation.Translate_Language(filename, "Phone", "NoReal", "None")
        else:
            reality = Language.Translation.Translate_Language(filename, "Phone", "Real", "None")
            print(Font.Color.BLUE + "\n[I]" + Font.Color.WHITE + reality)

        number = phonenumbers.format_number(Phone, phonenumbers.PhoneNumberFormat.E164).replace("+", "")
        numberCode = phonenumbers.format_number(Phone, phonenumbers.PhoneNumberFormat.INTERNATIONAL).split(" ")[0]
        numberNation = phonenumbers.region_code_for_country_code(int(numberCode))
        localNumber = phonenumbers.format_number(Phone, phonenumbers.PhoneNumberFormat.E164).replace(numberCode, "")
        international = phonenumbers.format_number(Phone, phonenumbers.PhoneNumberFormat.INTERNATIONAL)
        nation = geocoder.country_name_for_number(Phone, "en")
        location = geocoder.description_for_number(Phone, "en")
        carrierName = carrier.name_for_number(Phone, "en")

        print(Font.Color.YELLOW + f"\n[v] INTERNATIONAL NUMBER: {international}")
        print(Font.Color.YELLOW + f"[v] LOCAL NUMBER: {localNumber}")
        print(Font.Color.YELLOW + f"[v] COUNTRY PREFIX: {numberCode}")
        print(Font.Color.YELLOW + f"[v] COUNTRY CODE: {numberNation}")
        print(Font.Color.YELLOW + f"[v] COUNTRY: {nation}")
        print(Font.Color.YELLOW + f"[v] AREA/ZONE: {location}")
        print(Font.Color.YELLOW + f"[v] CARRIER/ISP: {carrierName}")

        timezoneResult = "Unknown"
        for i, tz in enumerate(timezone.time_zones_for_number(Phone), start=1):
            print(Font.Color.YELLOW + f"[v] TIMEZONE N°{i}: {tz}")
            timezoneResult = tz
        sleep(2)

        if location:
            jsonfile_area = report.replace(num + ".txt", "Area_GeoLocation.json")
            zone = location.split(" ", 1)[1] if " " in location else location
            print(Font.Color.YELLOW + "\n[v]" + Font.Color.WHITE +
                  Language.Translation.Translate_Language(filename, "Phone", "Area", "None"))
            try:
                Phony.Get_GeoLocation(zone, "Lat", "Long", jsonfile_area, num, Type)
            except Exception:
                print(Font.Color.RED + "[!]" + Font.Color.WHITE + "SOMETHING WENT WRONG")

        zone = timezoneResult.split("/", 1)[-1] if timezoneResult != "Unknown" else "Unknown"
        if zone != "Unknown":
            print(Font.Color.YELLOW + "\n[v]" + Font.Color.WHITE +
                  Language.Translation.Translate_Language(filename, "Phone", "Zone", "None"))
            jsonfile_zone = report.replace(num + ".txt", "Zone_GeoLocation.json")
            Phony.Get_GeoLocation(zone, "Lat", "Long", jsonfile_zone, num, Type)

        print(Font.Color.GREEN + "\n[+]" + Font.Color.WHITE +
              Language.Translation.Translate_Language(filename, "Phone", "Affidability", "None"))
        sleep(2)
        if phonenumbers.is_possible_number(Phone):
            print(Font.Color.YELLOW + Language.Translation.Translate_Language(filename, "Phone", "Exist", "None"))
        else:
            print(Font.Color.RED + Language.Translation.Translate_Language(filename, "Phone", "NoExist", "None"))

        with open(report, "a") as f:
            f.write("INTERNATIONAL NUMBER: " + international + "\n")
            f.write("LOCAL NUMBER: " + localNumber + "\n")
            f.write("COUNTRY PREFIX: " + numberCode + "\n")
            f.write("COUNTRY CODE: " + numberNation + "\n")
            f.write("COUNTRY: " + nation + "\n")
            f.write("AREA/ZONE: " + location + "\n")
            f.write("CARRIER/ISP: " + carrierName + "\n")
            f.write("TIMEZONE: " + timezoneResult + "\n")

        if code == 1:
            with open("Temp/Phone/Code.txt", "w") as f:
                f.write(numberNation)

        # Formatting phone numbers
        formatted2 = international.replace(numberCode, "").replace(" ", "-")
        formatted3 = formatted2.replace("-", "", 1)
        formatted4 = international.replace(numberCode, "0").replace(" ", "")
        formatted1 = f"(%2B{numberCode}){formatted2.replace('-', '', 1)}"
        formatted5 = formatted4.replace("0", "")
        phoneList.extend([formatted1, formatted2, formatted4, formatted5])

        print(Font.Color.GREEN + "\n[+]" + Font.Color.WHITE + "FORMATTING PHONE NUMBER COMPLETED.")

        return phoneList