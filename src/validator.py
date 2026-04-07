import phonenumbers
from phonenumbers import geocoder


def is_phone_matching_country(phone_str, country_name):

    try:
        if not phone_str.startswith('+'):
            phone_str = "+" + phone_str

        parsed_number = phonenumbers.parse(phone_str, None)
        if not phonenumbers.is_valid_number(parsed_number):
            return False

        number_country = geocoder.country_name_for_number(parsed_number, "en")

        return country_name.lower() in number_country.lower()
    except Exception:
        return False


# import phonenumbers
# from phonenumbers import geocoder
#
#
# def is_phone_matching_country(phone_str, location_name):
#     if not location_name or location_name.lower() == "no info":
#         return False
#
#     try:
#         if not phone_str.startswith('+'):
#             phone_str = "+" + phone_str
#
#         parsed_number = phonenumbers.parse(phone_str, None)
#         if not phonenumbers.is_valid_number(parsed_number):
#             return False
#
#         number_country = geocoder.country_name_for_number(parsed_number, "en")
#
#         if not number_country:
#             return False
#
#         return number_country.lower() in location_name.lower()
#     except Exception:
#         return False