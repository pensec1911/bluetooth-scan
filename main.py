import asyncio
from bleak import BleakScanner

async def scan(timeout: float = 10.0) -> list[dict]:
    found = await BleakScanner.discover(timeout=timeout, return_adv=True)
    return [
        {
            "address": device.address,
            "rssi": adv.rssi,
            "name": adv.local_name or device.name or "(unknown)",
        }
        for device, adv in sorted(found.values(), key=lambda x: x[1].rssi, reverse=True)
    ]

def main(timeout: float = 10.0) -> None:
    print(f"Scanning for {timeout:g} seconds...")
    devices = asyncio.run(scan(timeout))
    for d in devices:
        print(f"{d['address']}  {d['rssi']:>4} dBm  {d['name']}")
    print(f"{len(devices)} device(s) found")

if __name__ == "__main__":
    main()
