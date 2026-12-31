# `phone_number_input.dart`

<small>`utils/phone_number_input.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/phone_number_input.dart)</small>

## class `PhoneNumberInput`

What the user typed on the phone-setup screen, interpreted for one country.

Validation used to be a digit count against `IntlCountryData`'s
telephoneMin/MaxLength. Those are a single fixed length per country and are
wrong wherever numbers vary — Estonia was declared 10/10 against a real
range of 7-8, so no Estonian number could ever pass (#11209). Lengths now
come from libphonenumber metadata via `phone_numbers_parser`; the country
data is only the picker's names, flags and dial codes.

## Functions

### `_tryParse(PhoneNumber Function() attempt)`

### `_isoOrNull(String code)`
