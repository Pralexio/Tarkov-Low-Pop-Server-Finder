from datetime import datetime
from zoneinfo import ZoneInfo

LOW_POP_START = 1
LOW_POP_END   = 8

EFT_SERVERS = {
    "AF - Africa": [
        ["Africa",                   "Africa/Johannesburg"],  
        ["AF-Nigeria",               "Africa/Lagos"],         
    ],
    "ASI - Asia": [
        ["Korea",                    "Asia/Seoul"],           
        ["Japan",                    "Asia/Tokyo"],           
        ["Asia CENTRAL",             "Asia/Almaty"],          
        ["Singapore",                "Asia/Singapore"],       
        ["China",                    "Asia/Shanghai"],        
        ["Malaysia",                 "Asia/Kuala_Lumpur"],    
    ],
    "EUR - Europe": [
        ["Europe WEST",              "Europe/London"],        
        ["Europe NORTH",             "Europe/Stockholm"],     
        ["Europe CENTRAL",           "Europe/Berlin"],        
        ["Europe SOUTH",             "Europe/Rome"],          
        ["Europe EAST",              "Europe/Bucharest"],     
    ],
    "ME - Middle East": [
        ["Middle East",              "Asia/Riyadh"],         
        ["ME - Dubai",               "Asia/Dubai"],           
    ],
    "OCE - Oceania": [
        ["Australia",                "Australia/Sydney"],     
        ["New Zealand",              "Pacific/Auckland"],     
    ],
    "RUS - Russia": [
        ["Russia WEST",              "Europe/Moscow"],        
        ["Russia CENTRAL",           "Asia/Yekaterinburg"],   
        ["Russia EAST",              "Asia/Vladivostok"],     
    ],
    "SAM - South America": [
        ["South America",            "America/Sao_Paulo"],   
        ["SA - Colombia",            "America/Bogota"],       
        ["Mexico",                   "America/Mexico_City"],  
    ],
    "USA - North America": [
        ["North America NORTH EAST", "America/New_York"],     
        ["North America SOUTH EAST", "America/New_York"],     
        ["North America CENTRAL",    "America/Chicago"],      
        ["North America SOUTH",      "America/Denver"],       
        ["North America WEST",       "America/Los_Angeles"],  
    ],
}

def is_low_pop(tz_name):
    local = datetime.now(ZoneInfo(tz_name))
    return LOW_POP_START <= local.hour < LOW_POP_END, local.strftime("%H:%M")

def show_all():
    print()
    for region, servers in EFT_SERVERS.items():
        print(f"── {region}")
        for name, tz in servers:
            low, time_str = is_low_pop(tz)
            tag = "  💤 LOW POP" if low else ""
            print(f"   {name:<30} {time_str}{tag}")
        print()

def show_low_pop():
    print()
    found = False
    for region, servers in EFT_SERVERS.items():
        hits = []
        for name, tz in servers:
            low, time_str = is_low_pop(tz)
            if low:
                hits.append((name, time_str))
        if hits:
            print(f"── {region}")
            for name, time_str in hits:
                print(f"   {name:<30} {time_str}  💤 LOW POP")
            print()
            found = True
    if not found:
        print("  No low pop servers right now.\n")

def main():
    while True:
        print("=" * 45)
        print("   EFT Low Pop Checker")
        print("=" * 45)
        print("1. All servers + local time")
        print("2. LOW POP servers only")
        print("3. Quit")

        try:
            choice = int(input("> "))
        except ValueError:
            print("Invalid input.\n")
            continue

        if choice == 1:
            show_all()
        elif choice == 2:
            show_low_pop()
        elif choice == 3:
            break
        else:
            print("Invalid option.\n")

        input("Press Enter to continue...")
        print()

main()