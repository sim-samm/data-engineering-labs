import requests
import json
import sys

# Waffle Busses
bus_ids = [ 2901, 2914, 2922, 2938, 3009, 3010, 3016, 3018, 3019, 3021, 3023, 3031, 3032, 3033, 3034, 3038, 3042, 3045, 3102, 3104, 3108, 3112, 3113, 3117, 3118, 3123, 3124, 3125, 3127, 3130, 3134, 3139, 3140, 3143, 3145, 3153, 3157, 3160, 3163, 3202, 3203, 3206, 3209, 3210, 3220, 3224, 3225, 3229, 3233, 3234, 3240, 3241, 3242, 3243, 3245, 3246, 3248, 3249, 3251, 3257, 3261, 3262, 3264, 3268, 3305, 3314, 3321, 3404, 3409, 3410, 3415, 3416, 3419, 3501, 3502, 3504, 3505, 3506, 3507, 3509, 3511, 3513, 3514, 3516, 3519, 3523, 3524, 3533, 3535, 3537, 3542, 3543, 3544, 3545, 3546, 3547, 3553, 3559, 3566, 3567, 3569, 3572, 3576, 3602, 3606, 3608, 3610, 3620, 3622, 3625, 3630, 3634, 3640, 3644, 3648, 3702, 3707, 3715, 3716, 3719, 3721, 3724, 3725, 3727, 3731, 3732, 3734, 3737, 3745, 3747, 3748, 3750, 3802, 3805, 3907, 3913, 3917, 3918, 3919, 3920, 3921, 3930, 3931, 3932, 3935, 3936, 3938, 3941, 3942, 3943, 3949, 3957, 3960, 3961, 3964, 4002, 4004, 4005, 4007, 4012, 4013, 4014, 4017, 4019, 4026, 4031, 4034, 4035, 4037, 4038, 4039, 4041, 4042, 4049, 4051, 4057, 4058, 4060, 4062, 4064, 4071, 4201, 4202, 4204, 4207, 4216, 4218, 4227, 4231, 4234, 4235, 4237, 4302, 4513, 4516, 4519, 4520, 4521, 4531, 99222]

#Setup Run Variables
base_url = "https://BUS-DATA-API-HOST/api/getBreadCrumbs"
session = requests.Session()
output_length = int(sys.argv[1])if len(sys.argv) == 2 else len(bus_ids)

#Open file and prep for run
with open("bcsample.json", "w") as outfile:
    count = 0
    first = True

    #Process busses
    for bus in bus_ids:
        url = base_url + f'?vehicle_id={bus}'
        response = session.get(url=url)

        if not response.ok: #ensure response ok
            continue

        #Format JSON entry
        bus_data = response.json()
        entry = {
            "vehicle_id": bus,
            "crumbs": bus_data
        }

        #Add newline for current entry if not first
        if first:
            first = False
        else:
            outfile.write("\n")

        #Write entry to file
        json.dump(entry, outfile)


        #End processins at length and close JSON
        count += 1
        if count == output_length:
            break

print(f'Saved breadcrumbs from {count} busses')
